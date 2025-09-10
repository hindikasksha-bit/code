import glob
from natsort import natsorted
from moviepy import *

# === Paths ===
video_pattern = "/workspace/ComfyUI/output/video/ComfyUI*.mp4"
output_path = "/workspace/auto/data/final_short_video_with_transit.mp4"

# === Collect video clips ===
video_files = natsorted(glob.glob(video_pattern))
print("Videos found:", video_files)

if not video_files:
    raise FileNotFoundError("No video files found in /workspace/ComfyUI/output/video/")

clips = [VideoFileClip(v) for v in video_files]

# Concatenate video clips
final_clip = concatenate_videoclips(clips, method="compose")

# === Export final video ===
final_clip.write_videofile(
    output_path,
    fps=24,
    codec="libx264",
    audio_codec="aac",
    threads=4
)
