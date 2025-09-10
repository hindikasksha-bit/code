#!/bin/bash
# pixar.sh

set -e  # Exit if any command fails

# Paths
PROMPTS_FILE="/workspace/auto/data/prompts.json"
VIDEO_DIR="/workspace/ComfyUI/output/video"
LOG_FILE="/workspace/auto/pixar.log"

# Helper function to log with timestamp
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" | tee -a "$LOG_FILE"
}

log "🚀 Starting Pixar Workflow..."

# 1. Run Voice Silo
log "🎙️ Running voice_silo.py..."
python /workspace/auto/modules/voice_silo.py >> "$LOG_FILE" 2>&1

# 2. Run Image Prompt Silo
log "🖼️ Running image_prompt.py..."
python /workspace/auto/modules/image_prompt.py >> "$LOG_FILE" 2>&1

# 3. Count sentences in prompts.json
EXPECTED=$(grep -o '"sentence_[0-9]\+"' "$PROMPTS_FILE" | wc -l)
log "📑 Found $EXPECTED sentences in prompts.json"

# 4. Clear old videos
log "🧹 Clearing old videos in $VIDEO_DIR..."
rm -rf "$VIDEO_DIR"/*

# 5. Run Video Generation
log "🎞️ Running video_generation.py..."
python /workspace/auto/modules/video_generation.py >> "$LOG_FILE" 2>&1 &

# 6. Wait until the expected number of videos are generated
log "⏳ Waiting for $EXPECTED videos to be generated..."
while true; do
    COUNT=$(ls -1 "$VIDEO_DIR"/*.mp4 2>/dev/null | wc -l)
    if [ "$COUNT" -ge "$EXPECTED" ]; then
        log "✅ $COUNT videos generated (expected: $EXPECTED)"
        break
    else
        log "⌛ $COUNT / $EXPECTED videos ready. Retrying in 30s..."
        sleep 30
    fi
done

# 7. Run Video Maker
log "🎬 Running video_maker.py..."
python /workspace/auto/modules/video_maker.py >> "$LOG_FILE" 2>&1

# 8. Run Video Processor
log "🛠️ Running video_processor.py..."
python /workspace/auto/modules/video_processor.py >> "$LOG_FILE" 2>&1

# 9. Run Send Mail Silo
log "📧 Running send_nur.py..."
python /workspace/auto/modules/send_nur.py >> "$LOG_FILE" 2>&1

log "🎉 Pixar Workflow Finished!"




