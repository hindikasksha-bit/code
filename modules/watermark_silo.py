import os
import shlex

def add_watermark(input_video, output_video, text="MyChannel", font_size=36, font_color="white", speed=2):
    """
    Add looping vertical sliding watermark text.
    """
    font_path = "/System/Library/Fonts/Supplemental/Arial.ttf"  # Adjust if missing

    filter_complex = (
        f"drawtext=text='{text}':"
        f"fontfile='{font_path}':"
        f"fontcolor={font_color}:"
        f"fontsize={font_size}:"
        f"box=1:boxcolor=black@0.5:boxborderw=5:"
        f"x=(w-text_w)/2:"
        f"y=mod(n*{speed}\\,h+text_h)-text_h"
    )

    cmd = [
        "ffmpeg", "-y", "-i", input_video,
        "-vf", f"\"{filter_complex}\"",
        "-c:a", "copy", output_video
    ]

    # safer: run as string
    command_str = " ".join(cmd)
    print("Running FFmpeg command:")
    print(command_str)
    os.system(command_str)


# Example usage
add_watermark(
    input_video="/Users/aaliyabanu/Desktop/hindi-story-bot/output_with_bgm.mp4",
    output_video="/Users/aaliyabanu/Desktop/hindi-story-bot/watermarked_output.mp4",
    text="AI Hindi Kahaniyaan",
    font_size=32,
    font_color="white",
    speed=2   # lower = slower
)
