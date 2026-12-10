#!/usr/bin/env python3
"""Build the five GRE vocabulary pages from the local ECDICT and GRE-Flashcards CSVs."""

import csv
import re
import string
from collections import Counter
from dataclasses import dataclass
from html import escape
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "sources/raw/gre"
OUTPUT = ROOT / "docs/english/gre"

WORD_LISTS = (
    "Gregmat", "Magoosh", "Manhattan", "Prep Scholar", "Powerscore",
    "Vince Kotchian / Brian McElroy", "Greenlight Basic", "Greenlight Advanced",
)
WORD_FORMS = {
    "bloviated": "bloviate",
    "felicitious": "felicitous",
    "gamboled": "gambol",
    "hyberbole": "hyperbole",
    "meterological": "meteorological",
    "plebian": "plebeian",
    "portentious": "portentous",
    "viturperate": "vituperate",
    "repertorial": "repertory",
    "blasé": "blase",
    "naïve": "naive",
    "précis": "precis",
    "machinations": "machination",
    "stymy": "stymie",
}
# Add common GRE senses where the dictionary has only an obscure or mismatched English gloss.
ENGLISH_SENSES = {
    "acumen": "n. ability to understand situations and make sound judgments quickly",
    "adulterate": "v. make a substance impure by adding an inferior material",
    "aggrandize": "v. increase the power, status, or apparent importance of someone or something",
    "amalgamate": "v. combine separate parts or organizations into one",
}
ACADEMIC_TAGS = {"zk", "gk", "cet4", "cet6", "ky", "toefl", "ielts"}
DOMAIN = re.compile(r"\[(?:化学?|医学?|法(?:律)?|经济?|计(?:算机)?|电子?|生(?:物)?|机(?:械)?|建(?:筑)?|军(?:事)?|网络|物理?|数学?|地(?:理|质)?|农(?:业)?|心理|语(?:言)?|金融|会计|商(?:业)?|纺织|兽医|药(?:学)?|食品)\]")
HAN = re.compile(r"[\u3400-\u9fff]")
HEADWORD = re.compile(r"[a-z]+(?:[ -][a-z]+)*|e\.g\.")
POS = {"s": "adj.", "s.": "adj.", "v": "v.", "n": "n.", "a": "adj.", "a.": "adj.", "r": "adv.", "r.": "adv."}
# Entity protection keeps source punctuation literal in Markdown tables and Vue templates.
ENTITIES = {ord(char): f"&#{ord(char)};" for char in "|\\`*_[]${}~!"}

TIERS = (
    ("core-high", "高频必背核心词库", 16, "每词见于至少三份国际备考词表。"),
    ("core-essential", "核心主干词库", 24, "每词见于两份国际备考词表，或见于一份且带 ECDICT 的 GRE 标签。"),
    ("advanced-intl", "国际进阶拓展词库", 12, "每词见于一份国际备考词表，且无 ECDICT 的 GRE 标签。"),
    ("syllabus-academic", "考纲通用学术词库", 26, "收录前三层以外同时带 GRE 及其他考试标签的词。"),
    ("syllabus-rare", "考纲高难生僻词库", 26, "收录前三层以外、且无其他指定考试标签的 ECDICT GRE 词。"),
)


@dataclass(frozen=True)
class Entry:
    phonetic: str
    chinese: str
    english: str
    tags: frozenset[str]


def headword(text):
    return " ".join(normalize("NFC", text).lower().split())


def read_frequencies():
    # The supplied vocabulary CSV uses Western European encoding.
    with (SOURCE / "gre-flashcards-vocab.csv").open(encoding="cp1252", newline="") as file:
        rows = list(csv.DictReader(file))
    columns = [
        {
            WORD_FORMS.get(word, word)
            for row in rows
            for word in headword(row[name]).split(" or ")
            if word
        }
        for name in WORD_LISTS
    ]
    frequencies = Counter(word for column in columns for word in column)
    invalid = {word for word in frequencies if not HEADWORD.fullmatch(word)}
    assert not invalid, f"Unexpected international headwords: {sorted(invalid)}"
    return frequencies


def senses(text):
    return [line.strip() for line in text.replace(r"\n", "\n").splitlines() if line.strip()]


def shorten(text, limit, breaks):
    if len(text) <= limit:
        return text
    boundary = max(text.rfind(char, limit // 2, limit) for char in breaks)
    return text[:boundary if boundary != -1 else limit].rstrip(" ,，；;") + "…"


def chinese_gloss(text):
    lines = [line for line in senses(text) if HAN.search(line)]
    general = [line for line in lines if not DOMAIN.search(line)]
    # Preserve a specialist sense if the dictionary has no general-language gloss.
    return "；".join(shorten(line, 72, "，,；;、 ") for line in (general or lines)[:2])


def english_gloss(text):
    definitions = []
    for line in senses(text)[:2]:
        prefix, space, gloss = line.partition(" ")
        if space:
            line = f"{POS.get(prefix, prefix)} {gloss.lstrip()}"
        definitions.append(shorten(line, 78, " ,;"))
    return "；".join(definitions) or "—"


def read_dictionary(frequencies):
    entries = {}
    tagged = set()
    with (SOURCE / "ecdict.csv").open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            word = headword(row["word"])
            tags = frozenset(row["tag"].split())
            if word not in frequencies and "gre" not in tags:
                continue
            assert word not in entries, f"Duplicate ECDICT headword: {word}"
            if "gre" in tags:
                tagged.add(word)
            phonetic = " ".join(row["phonetic"].split()).strip(" /").replace("ә", "ə").replace("Ә", "ə")
            chinese = chinese_gloss(row["translation"])
            if word == "goosebumps" and not chinese:
                # ECDICT refers this form to goose pimples.
                chinese = "n. 鸡皮疙瘩"
            entries[word] = Entry(
                f"/{phonetic}/" if phonetic else "—", chinese,
                english_gloss(ENGLISH_SENSES.get(word, row["definition"])), tags,
            )

    if "misattribute" in frequencies and "misattribute" not in entries:
        entries["misattribute"] = Entry(
            "/ˌmɪsəˈtrɪbjuːt/", "v. 将作品、言论或原因错误地归于某人或某事物",
            "v. assign something to the wrong author, source, or cause", frozenset(),
        )
    missing = (frequencies.keys() | tagged) - entries.keys()
    assert not missing, f"Dictionary entries missing: {sorted(missing)}"
    invalid = {word for word in entries if not HEADWORD.fullmatch(word)}
    assert not invalid, f"Unexpected headwords: {sorted(invalid)}"
    empty = [word for word, entry in entries.items() if not HAN.search(entry.chinese)]
    assert not empty, f"Chinese gloss missing: {empty}"
    return entries, tagged


def split_tiers(frequencies, entries, tagged):
    high = {word for word, count in frequencies.items() if count >= 3}
    essential = {word for word, count in frequencies.items() if count == 2 or count == 1 and word in tagged}
    advanced = frequencies.keys() - high - essential
    remainder = tagged - frequencies.keys()
    academic = {word for word in remainder if entries[word].tags & ACADEMIC_TAGS}
    rare = remainder - academic
    tiers = [high, essential, advanced, academic, rare]
    assert set.union(*tiers) == frequencies.keys() | tagged, "Source coverage mismatch"
    assert sum(map(len, tiers)) == len(set.union(*tiers)), "Overlapping tiers"
    assert sum(map(len, tiers)) >= 8350, "Vocabulary count below acceptance threshold"
    return tiers


def groups(words, size, international):
    if international:
        count, extra = divmod(len(words), size)
        offset = 0
        for index in range(size):
            length = count + (index < extra)
            yield f"List {index + 1}", words[offset:offset + length]
            offset += length
    else:
        by_letter = {letter: [] for letter in string.ascii_lowercase}
        for word in words:
            by_letter[word[0]].append(word)
        for letter, group in by_letter.items():
            yield letter.upper(), group


def literal(text):
    return escape(text, quote=False).translate(ENTITIES)


def table_row(cells):
    return "| " + " | ".join(literal(cell) for cell in cells) + " |"


def self_test(label, words, entries, international):
    lines = [f"<details><summary>{label} 默写自测</summary>", ""]
    if international:
        lines.extend(["**汉译英**", ""])
        # Separate Chinese cues from the table order so position cannot reveal the answer.
        lines.extend(f"1. {literal(entries[word].chinese)}" for word in reversed(words))
        lines.extend(["", "**英译汉**", ""])
    lines.extend(
        "、".join(map(literal, words[offset:offset + 12]))
        for offset in range(0, len(words), 12)
    )
    lines.extend(["", "</details>", ""])
    return lines


def render(tier, words, entries, frequencies):
    slug, title, size, description = TIERS[tier - 1]
    international = tier <= 3
    columns = ("单词", "音标", "中文释义", "英文释义", "频次") if international else ("单词", "音标", "核心释义")
    study = (
        "默写时先遮住词表。汉译英按逆序出题，英译汉按表中顺序出题。频次按命中的备考词表计算。"
        if international else "默写时先遮住词表，按单元回忆每个词的核心义，再回表核对。"
    )
    lines = [
        "---", "outline: [2, 2]", "pageClass: gre-vocabulary", "---", "",
        "<!-- Generated by scripts/build_gre_vocab.py -->", "",
        f"# {title}", "",
        f"第 {tier} 层 · {len(words):,} 词。{description}{study}", "",
        "[分层路线与数据许可](./#gre-考纲词库体系) · [句子等价同义词群与词根](./vocab-se-synonyms)", "",
    ]
    for label, group in groups(sorted(words), size, international):
        lines.extend([f"## {label}", "", table_row(columns), table_row(["---"] * len(columns))])
        for word in group:
            entry = entries[word]
            cells = (word, entry.phonetic, entry.chinese)
            if international:
                cells += (entry.english, str(frequencies[word]))
            lines.append(table_row(cells))
        lines.append("")
        lines.extend(self_test(label, group, entries, international))
    return OUTPUT / f"vocab-{slug}.md", "\n".join(lines)


def main():
    frequencies = read_frequencies()
    entries, tagged = read_dictionary(frequencies)
    tiers = split_tiers(frequencies, entries, tagged)
    pages = [render(index, words, entries, frequencies) for index, words in enumerate(tiers, start=1)]
    details = 0
    for (path, page), (_, _, size, _) in zip(pages, TIERS):
        assert r"\n" not in page and not re.search("[әӘ]", page), path.name
        assert page.count("<details><summary>") == page.count("</details>") == size, path.name
        columns = 5 if size in (16, 24, 12) else 3
        for line in page.splitlines():
            if line.startswith("|"):
                assert line.count("|") == columns + 1 and not re.search(r"[<>]", line), path.name
        details += size
    assert details == 104, details
    for path, page in pages:
        path.write_text(page, encoding="utf-8")

    print(f"国际词表去重 {len(frequencies):,}，ECDICT GRE 标签 {len(tagged):,}，并集 {len(entries):,}")
    print("五层词数：" + " / ".join(f"{len(words):,}" for words in tiers))
    print(f"层间重叠 0；空中文释义 0；字面 \\n 残留 0；西里尔 ә 残留 0；折叠自测 {details}")


if __name__ == "__main__":
    main()
