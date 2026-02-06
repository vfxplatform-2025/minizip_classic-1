#!/usr/bin/env bash
set -e

echo "▶▶ get_source.sh for minizip_classic-${version:-1.2.13}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="$SCRIPT_DIR/source"
TMP_DIR="$(mktemp -d)"

echo "📦 Downloading minizip master archive…"
curl -fsSL -o "$TMP_DIR/minizip-master.tar.gz" \
     "https://codeload.github.com/nmoinvaz/minizip/tar.gz/master"

echo "📂 Extracting archive…"
tar -xzf "$TMP_DIR/minizip-master.tar.gz" -C "$TMP_DIR"

# 압축 풀린 디렉터리 (예: minizip-master, minizip-ng-master 등)
EXTRACTED_DIR=$(find "$TMP_DIR" -maxdepth 1 -type d -name "*minizip*" | head -n1)
if [ -z "$EXTRACTED_DIR" ]; then
  echo "❌ Could not find extracted dir under $TMP_DIR"
  exit 1
fi

# target 폴더 준비
mkdir -p "$TARGET_DIR"

# 필요한 헤더, 소스를 각각 트리 전체에서 찾아 복사
for f in zip.h unzip.h ioapi.h zip.c unzip.c ioapi.c; do
  SRC_PATH=$(find "$EXTRACTED_DIR" -type f -name "$f" | head -n1)
  if [ -z "$SRC_PATH" ]; then
    echo "❌ File not found in tree: $f"
    exit 1
  fi
  echo "📋 Copying $f"
  cp "$SRC_PATH" "$TARGET_DIR/"
done

echo "✅ Headers & sources downloaded into $TARGET_DIR"

# 임시 디렉토리 정리
rm -rf "$TMP_DIR"

