import whisper
import os
import json
from tqdm import tqdm

VIDEO_FOLDER = "videos"
OUTPUT_FOLDER = "transcripts"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

print("Loading Whisper model...")
model = whisper.load_model("base")

video_files = [f for f in os.listdir(VIDEO_FOLDER) if f.endswith(".mp4")]

for video in tqdm(video_files):

    video_path = os.path.join(VIDEO_FOLDER, video)

    result = model.transcribe(video_path)

    segments = []

    for seg in result["segments"]:
        segments.append({
            "start_time": seg["start"],
            "end_time": seg["end"],
            "text": seg["text"]
        })

    output_file = os.path.join(
        OUTPUT_FOLDER,
        video.replace(".mp4", ".json")
    )

    with open(output_file, "w") as f:
        json.dump(segments, f, indent=4)

print("All videos transcribed successfully.")