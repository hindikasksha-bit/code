#!/bin/bash
set -e  # Exit immediately if a command fails

# Step 1: Setup in /workspace/auto
cd /workspace/auto
echo ">>> Installing Python requirements from auto..."
pip install -r requirements.txt

# Step 2: Install system dependencies
echo ">>> Installing nano and ffmpeg..."
apt-get update -y
apt-get install -y nano ffmpeg

# Step 3: Setup in /workspace/ComfyUI
cd /workspace/ComfyUI
echo ">>> Installing Python requirements for ComfyUI..."
pip install -r requirements.txt

# Step 4: Run ComfyUI
echo ">>> Starting ComfyUI..."
exec python main.py --listen 0.0.0.0 --port 8188
