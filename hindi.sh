#!/bin/bash
set -e

LOGFILE="/workspace/auto/HindiKahania.log"
PROMPTS_FILE="/workspace/auto/data/prompts.json"
VIDEO_DIR="/workspace/ComfyUI/output/video"

# Reset log file
echo "============================================" > "$LOGFILE"
echo "   🚀 Starting Hindi Kahaniyan Workflow" >> "$LOGFILE"
echo "   Timestamp: $(date)" >> "$LOGFILE"
echo "============================================" >> "$LOGFILE"

cd /workspace/auto

# Step 1: Run voice_silo.py
echo "[INFO] Running voice_silo.py..."
python modules/voice_silo.py >> "$LOGFILE" 2>&1

# Step 2: Run image_prompt.py
echo "[INFO] Running image_prompt.py..."
python modules/image_prompt_village.py >> "$LOGFILE" 2>&1

# Step 3: Clean video directory
echo "[INFO] Cleaning video directory..."
rm -f $VIDEO_DIR/*.mp4

# Step 4: Run video_generationSilo.py (runs alongside ComfyUI in background)
echo "[INFO] Running video_generationSilo.py..."
python modules/video_generationSilo.py >> "$LOGFILE" 2>&1 &

# Step 5: Count required sentences from prompts.json (grep-based)
required=$(grep -o '"sentence_[0-9]\+"' "$PROMPTS_FILE" | wc -l)
echo "[INFO] Waiting for $required video files to be generated..."

while true; do
    count=$(ls -1 $VIDEO_DIR/*.mp4 2>/dev/null | wc -l)
    echo "[CHECK] $count/$required videos created"

    if [ "$count" -eq "$required" ]; then
        echo "[SUCCESS] All $required videos generated!" | tee -a "$LOGFILE"
        break
    fi
    sleep 10
done

# Step 6: Run video_maker.py
echo "[INFO] Running video_maker.py..."
python modules/video_maker.py >> "$LOGFILE" 2>&1

# Step 7: Run video_processor.py
echo "[INFO] Running video_processor.py..."
python modules/video_processor.py >> "$LOGFILE" 2>&1

echo "============================================" >> "$LOGFILE"
echo "   🎉 Hindi Kahaniyan Workflow Completed" >> "$LOGFILE"
echo "   Timestamp: $(date)" >> "$LOGFILE"
echo "============================================" >> "$LOGFILE"

echo "[DONE] Hindi Kahaniyan workflow finished!"
