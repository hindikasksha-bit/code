#!/bin/bash
set -e

# Wrapper config
WRAPPER_LOG="/workspace/auto/cat_wrapper.log"
JSON_DIR="/workspace/auto/json_inputs"        # Folder containing multiple JSON files
MAIN_PROMPT_JSON="/workspace/auto/data/cat_prompts.json"  # The file your workflow uses
WORKFLOW_SCRIPT="/workspace/auto/cat.sh"         # Your existing cat workflow script

# Colors
GREEN="\033[1;32m"
CYAN="\033[1;36m"
NC="\033[0m"

# Reset wrapper log
echo "============================================" > "$WRAPPER_LOG"
echo "   🚀 Starting Cat Wrapper Workflow" >> "$WRAPPER_LOG"
echo "   Timestamp: $(date)" >> "$WRAPPER_LOG"
echo "============================================" >> "$WRAPPER_LOG"

# Loop over all JSON files
for json_file in "$JSON_DIR"/*.json; do
    echo -e "${CYAN}[$(date +"%Y-%m-%d %H:%M:%S")] [INFO] Processing $json_file...${NC}" | tee -a "$WRAPPER_LOG"
    
    # Copy current JSON to main prompt JSON
    cp "$json_file" "$MAIN_PROMPT_JSON"
    
    # Run the cat workflow script
    echo -e "${CYAN}[$(date +"%Y-%m-%d %H:%M:%S")] [INFO] Running workflow for $json_file${NC}" | tee -a "$WRAPPER_LOG"
    bash "$WORKFLOW_SCRIPT" >> "$WRAPPER_LOG" 2>&1
    
    echo -e "${GREEN}[$(date +"%Y-%m-%d %H:%M:%S")] [DONE] Finished workflow for $json_file${NC}" | tee -a "$WRAPPER_LOG"
done

echo "============================================" >> "$WRAPPER_LOG"
echo "   🎉 All JSON workflows completed!" >> "$WRAPPER_LOG"
echo "   Timestamp: $(date)" >> "$WRAPPER_LOG"
echo "============================================"

echo -e "${GREEN}[$(date +"%Y-%m-%d %H:%M:%S")] [DONE] Wrapper workflow finished!${NC}"

