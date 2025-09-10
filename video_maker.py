import glob
from natsort import natsorted
from moviepy import *

# === Paths ===
video_pattern = "/workspace/ComfyUI/output/video/ComfyUI*.mp4"
voice_path = "/workspace/auto/data/output.mp3"
output_path = "/workspace/auto/data/final_short_video_with_transit.mp4"

# === Collect video clips ===
video_files = natsorted(glob.glob(video_pattern))
print("Videos found:", video_files)

if not video_files:
    raise FileNotFoundError("No video files found in /workspace/ComfyUI/output/video/")

clips = [VideoFileClip(v) for v in video_files]

# Concatenate video clips
final_clip = concatenate_videoclips(clips, method="compose")

# === Load voiceover ===
audio = AudioFileClip(voice_path)
audio_duration = audio.duration
video_duration = final_clip.duration

# === Extend video if audio is longer ===
if audio_duration > video_duration:
    print(f"Audio ({audio_duration:.2f}s) is longer than video ({video_duration:.2f}s). Extending...")
    last_frame_img = final_clip.get_frame(video_duration - 0.1)
    last_frame = ImageClip(last_frame_img).with_duration(audio_duration - video_duration).with_audio(None)
    final_clip = concatenate_videoclips([final_clip, last_frame])

# === Attach audio ===
final_clip = final_clip.with_audio(audio)

# === Export final video ===
final_clip.write_videofile(
    output_path,
    fps=24,
    codec="libx264",
    audio_codec="aac",
    threads=4
)

print(f"✅ Final video exported to {output_path}")

