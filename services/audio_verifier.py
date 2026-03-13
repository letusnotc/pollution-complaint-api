import time
import subprocess
import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def trim_video(video_path, output_path="outputs/audio/trimmed.mp4"):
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

    if duration <= 8:
        return video_path

    subprocess.run([
        "ffmpeg",
        "-i", video_path,
        "-t", "8",
        "-c", "copy",
        output_path,
        "-y"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    return output_path

# ---------------- Audio + Visual Verification ----------------
def verify_audio_visual_complaint(video_path, category):
    trimmed_video = trim_video(video_path)

    print(f"Uploading {trimmed_video}...")

    video_file = genai.upload_file(path=trimmed_video)

    while video_file.state.name == "PROCESSING":
        time.sleep(2)
        video_file = genai.get_file(video_file.name)

    prompt = f"""
    Analyze this video complaint for {category} pollution.

    Determine whether sound source is naturally environmental or artificially introduced near recorder.

    Check:
    - acoustic persistence
    - frequency spread
    - indoor echo vs outdoor reverberation
    - visual consistency with sound source

    Return valid JSON only:
    {{
      "decision":"verified|uncertain|rejected",
      "acoustic_evidence":"short",
      "visual_consistency":"short",
      "reason":"under 20 words"
    }}
    """

    response = model.generate_content([video_file, prompt])

    return response.text