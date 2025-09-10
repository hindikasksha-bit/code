import requests
import json
import math
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
with open("data/timestamps.json", "r", encoding="utf-8") as f:
    timestamps = json.load(f)
with open("data/prompts.json", "r", encoding="utf-8") as f:
    images = json.load(f)
images=images["images"]    

# ----------------------
# CONFIG
# ----------------------
COMFYUI_API = "https://hyry4evte46byh-8188.proxy.runpod.net/"   # local comfyui server
WORKFLOW_JSON_PATH = "/workspace/ComfyUI/user/default/workflows/model1.json"  # your WAN/Video workflow json
FPS = 16   # you can change to 24 for smoother video

# ----------------------
# INPUTS
# ----------------------




# ----------------------
# FUNCTIONS
# ----------------------

def load_workflow():
    """Load base workflow JSON."""
    with open(WORKFLOW_JSON_PATH, "r") as f:
        return json.load(f)

def send_to_comfy(workflow):
    """Send workflow to comfyui API."""
    payload = {"prompt": workflow}
    r = requests.post(f"{COMFYUI_API}/prompt", json=payload)
    if r.status_code == 200:
        print("✅ Sent to ComfyUI:", r.json())
    else:
        print("❌ Error:", r.text)

def generate_videos():
    for idx, ts in enumerate(timestamps, start=1):
        duration = ts["end_time"] - ts["start_time"]
        length = math.ceil(duration * FPS)

        # Load fresh workflow each time
        workflow = load_workflow()

        # ⚠️ Replace these with your actual node IDs in workflow.json
        TEXT_NODE_ID = "89"        # node where text prompt goes
        LENGTH_NODE_ID = "74"     # node for video length (frames)
        FPS_NODE_ID = "88"        # node for fps if exists

        # Inject prompt
        workflow[TEXT_NODE_ID]["inputs"]["text"] = images[f"sentence_{idx}"]

        # Inject length
        workflow[LENGTH_NODE_ID]["inputs"]["length"] = length

        # Inject fps (if your workflow has fps as input)
        if "fps" in workflow[FPS_NODE_ID]["inputs"]:
            workflow[FPS_NODE_ID]["inputs"]["fps"] = FPS

        print(f"▶️ Generating video {idx}: {duration:.2f}s ({length} frames)")

        send_to_comfy(workflow)

# ----------------------
# MAIN
# ----------------------
if __name__ == "__main__":
    generate_videos()
