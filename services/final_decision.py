import os
import subprocess

from services.image_verifier import verify_scene
from services.audio_verifier import verify_audio_visual_complaint


def extract_frame(video_path, output_path="outputs/frames/frame.jpg"):
    probe = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            video_path
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    duration = float(probe.stdout.strip())
    midpoint = duration / 2

    subprocess.run([
        "ffmpeg",
        "-i", video_path,
        "-ss", str(midpoint),
        "-vframes", "1",
        output_path,
        "-y"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    return output_path

# ---------------- Final Decision ----------------
def process_complaint(category, file_path):
    ext = os.path.splitext(file_path)[1].lower()

    image_exts = [".jpg", ".jpeg", ".png"]
    video_exts = [".mp4", ".mov", ".avi"]

    # -------- WATER / AIR --------
    if category in ["water pollution", "air pollution"]:

        if ext in image_exts:
            return verify_scene(file_path, category)

        elif ext in video_exts:
            frame_path = extract_frame(file_path)
            return verify_scene(frame_path, category)

    # -------- NOISE --------
    elif category == "noise pollution":

        if ext in video_exts:
            return verify_audio_visual_complaint(file_path, category)

        else:
            return {
                "verified": False,
                "reason": "video required for noise verification"
            }

    return {
        "verified": False,
        "reason": "unsupported file"
    }