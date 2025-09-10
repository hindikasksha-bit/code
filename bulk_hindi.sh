#!/bin/bash
set -e

DATA_DIR="/workspace/auto/data"
BULK_DIR="$DATA_DIR/bulk_stories_hindi"
TARGET_FILE="$DATA_DIR/story.json"

count=$(ls -1 "$BULK_DIR"/*.json 2>/dev/null | wc -l)

if [ "$count" -eq 0 ]; then
    echo "No story files found in $BULK_DIR"
    exit 1
fi

echo "Found $count story files. Starting processing..."

i=1
for story_file in "$BULK_DIR"/*.json; do
    echo "[$i/$count] Processing $(basename "$story_file")"

    # Copy story into story.json
    cp "$story_file" "$TARGET_FILE"

    # Run hindi.sh
    ./hindi.sh

    i=$((i+1))
done

echo "✅ All $count stories processed."
