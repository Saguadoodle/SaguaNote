#!/usr/bin/env bash
set -euo pipefail

# 用法：
#   ./scripts/export_pdf.sh /ee/digital-electronics/exam-cheatsheet exports/数字电子技术-期末速查表.pdf
# 说明：
#   先确保 docs/.vitepress/dist 已构建（若无会自动 npm run docs:build），
#   然后启动临时本地静态服务，使用本机 Chrome 无头打印为清爽 PDF 并自动清理服务。

if [ $# -lt 2 ]; then
  echo "用法: $0 <站点路径，如 /ee/digital-electronics/exam-cheatsheet> <输出PDF路径>"
  exit 1
fi

ROUTE="$1"
OUT_PDF="$2"
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DIST_DIR="$REPO_ROOT/docs/.vitepress/dist"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

if [ ! -x "$CHROME" ]; then
  echo "未找到 Google Chrome ($CHROME)，请在浏览器中运行 npm run docs:dev 后使用 Cmd+P 另存为 PDF。" >&2
  exit 1
fi

if [ ! -d "$DIST_DIR" ]; then
  (cd "$REPO_ROOT" && npm run docs:build)
fi

mkdir -p "$(dirname "$REPO_ROOT/$OUT_PDF")"

# 选择随机高位端口启动轻量静态服务器
PORT=$((41700 + RANDOM % 1000))
python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$DIST_DIR" >/dev/null 2>&1 &
SERVER_PID=$!
trap 'kill "$SERVER_PID" 2>/dev/null || true' EXIT

# 等待端口就绪
for _ in $(seq 1 20); do
  if curl -s "http://127.0.0.1:$PORT/" >/dev/null 2>&1; then
    break
  fi
  sleep 0.2
done

# 处理 cleanUrls 对应的 .html 文件路径
CLEAN_ROUTE="${ROUTE%/}"
if [ -z "$CLEAN_ROUTE" ]; then
  TARGET_URL="http://127.0.0.1:$PORT/"
elif [ -f "$DIST_DIR${CLEAN_ROUTE}/index.html" ]; then
  TARGET_URL="http://127.0.0.1:$PORT${CLEAN_ROUTE}/"
elif [ -f "$DIST_DIR${CLEAN_ROUTE}.html" ]; then
  TARGET_URL="http://127.0.0.1:$PORT${CLEAN_ROUTE}.html"
else
  TARGET_URL="http://127.0.0.1:$PORT${ROUTE}"
fi

ABS_OUT="$OUT_PDF"
case "$OUT_PDF" in
  /*) ;;
  *) ABS_OUT="$REPO_ROOT/$OUT_PDF" ;;
esac

"$CHROME" \
  --headless=new \
  --disable-gpu \
  --no-pdf-header-footer \
  --print-to-pdf="$ABS_OUT" \
  "$TARGET_URL" >/dev/null 2>&1

echo "已导出 PDF: $ABS_OUT"
