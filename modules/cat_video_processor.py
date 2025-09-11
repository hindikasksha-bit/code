import os

def add_bgm_only(input_video, music_path, output_video, bg_volume=0.5):
    """
    Add background music to a video, trimming it to the video length.
    Only BGM is added; original video audio is ignored.
    """
    cmd = (
        f'ffmpeg -y -i "{input_video}" -i "{music_path}" '
        f'-filter_complex "[1:a]volume={bg_volume}[a]" '
        f'-map 0:v -map "[a]" '
        f'-c:v libx264 -preset veryfast -crf 18 '
        f'-c:a aac -b:a 192k '
        f'-shortest "{output_video}"'
    )

    print("Running FFmpeg command:")
    print(cmd)
    os.system(cmd)


# Example usage:
add_bgm_only(
    input_video="/workspace/auto/data/final_short_video_with_transit.mp4",
    music_path="/workspace/auto/data/meow_final.mp3",
    output_video="/workspace/auto/data/output_with_bgm.mp4",
    bg_volume=0.075  # Adjust BGM volume
)
