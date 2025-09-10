#!/bin/bash
set -e

LOGFILE="/workspace/auto/HindiKahania.log"
PROMPTS_FILE="/workspace/auto/data/cat_prompts.json"
VIDEO_DIR="/workspace/ComfyUI/output/video"

# Colors
GREEN="\033[1;32m"
YELLOW="\033[1;33m"
CYAN="\033[1;36m"
NC="\033[0m" # No Color

# Reset log file
echo "============================================" > "$LOGFILE"
echo "   🚀 Starting Cat Workflow" >> "$LOGFILE"
echo "   Timestamp: $(date)" >> "$LOGFILE"
echo "============================================" >> "$LOGFILE"

cd /workspace/auto

timestamp() { date +"%Y-%m-%d %H:%M:%S"; }

# Step 3: Clean video directory
echo -e "${CYAN}[$(timestamp)] [INFO] Cleaning video directory...${NC}"
rm -f $VIDEO_DIR/*.mp4

# Step 4: Run video_generationSilo.py in background
echo -e "${CYAN}[$(timestamp)] [INFO] Running cat_video_generationSilo.py...${NC}"
python modules/cat_video_generationSilo.py >> "$LOGFILE" 2>&1 &

# Step 5: Count required videos
required=$(grep -o '"[0-9]\+"' "$PROMPTS_FILE" | wc -l)
echo -e "${CYAN}[$(timestamp)] [INFO] Waiting for $required video files to be generated...${NC}"

# Spinner + progress
spinner_chars='|/-\'
while true; do
    count=$(ls -1 $VIDEO_DIR/*.mp4 2>/dev/null | wc -l)
    spin_char=${spinner_chars:((count % 4)):1}
    printf "\r[$(timestamp)] [WAIT] Videos: $count/$required $spin_char"
    if [ "$count" -eq "$required" ]; then
        echo -e "\n${GREEN}[$(timestamp)] [SUCCESS] All $required videos generated!${NC}" | tee -a "$LOGFILE"
        break
    fi
    sleep 2
done

# Step 6: Run video_maker.py
echo -e "${CYAN}[$(timestamp)] [INFO] Running cat_video_maker.py...${NC}"
python modules/cat_video_maker.py >> "$LOGFILE" 2>&1

# Step 7: Run video_processor.py
echo -e "${CYAN}[$(timestamp)] [INFO] Running cat_video_processor.py...${NC}"
python modules/cat_video_processor.py >> "$LOGFILE" 2>&1

# Step 8: Run video_processor.py
echo -e "${CYAN}[$(timestamp)] [INFO] Running cat_sendu.py...${NC}"
python modules/cat_sendu.py >> "$LOGFILE" 2>&1

echo "============================================" >> "$LOGFILE"
echo "   🎉 Cat Workflow Completed" >> "$LOGFILE"
echo "   Timestamp: $(date)" >> "$LOGFILE"
echo "============================================" >> "$LOGFILE"

echo -e "${GREEN}[$(timestamp)] [DONE] Cat workflow finished!${NC}"
