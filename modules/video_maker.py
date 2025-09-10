import glob
from natsort import natsorted
from moviepy import *

# === Paths ===
video_pattern = "/workspace/ComfyUI/output/video/ComfyUI*.mp4"
voice_path = "/workspace/auto/data/output.mp3"  # <-- updated voice path
output_path = "/workspace/auto/data/final_short_video_with_transit.mp4"  # updated output path

# Get all video clips and sort naturally
video_files = natsorted(glob.glob(video_pattern))
print("Videos found:", video_files)

clips = []
crossfade_duration = 0  # seconds

# Load and prepare video clips
for video_path in video_files:
    clip = VideoFileClip(video_path)
    clips.append(clip)

# Concatenate videos
final_clip = concatenate_videoclips(clips, method="compose", padding=-crossfade_duration)

# === Add voiceover ===
audio = AudioFileClip(voice_path)

# Calculate the duration difference
audio_duration = audio.duration
video_duration = final_clip.duration

# If audio is longer, extend the video by holding the last frame
if audio_duration > video_duration:
    last_frame = final_clip.to_ImageClip(final_clip.get_frame(video_duration - 0.1))  # Take the last frame (just before the video ends)
    last_frame = last_frame.set_duration(audio_duration - video_duration)  # Hold the last frame for the remaining time
    last_frame = last_frame.set_audio(None)  # No audio for the last frame segment
    
    # Append the last frame to the final video
    final_clip = concatenate_videoclips([final_clip, last_frame])

# 🔹 Set audio
final_clip = final_clip.with_audio(audio)

# Export final video
final_clip.write_videofile(
    output_path,
    fps=24,
    codec="libx264",
    audio_codec="aac",
    threads=4
)
