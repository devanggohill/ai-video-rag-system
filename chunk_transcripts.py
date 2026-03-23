import os
import json

TRANSCRIPTS_FOLDER = "transcripts"
OUTPUT_FOLDER = "chunks"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

for file in os.listdir(TRANSCRIPTS_FOLDER):

    if file.endswith(".json"):

        path = os.path.join(TRANSCRIPTS_FOLDER, file)

        with open(path, "r") as f:
            segments = json.load(f)

        chunks = []

        for seg in segments:

            chunk = {
                "video_id": file.replace(".json",""),
                "start_time": seg["start_time"],
                "end_time": seg["end_time"],
                "text": seg["text"]
            }

            chunks.append(chunk)

        output_path = os.path.join(
            OUTPUT_FOLDER,
            file
        )

        with open(output_path,"w") as f:
            json.dump(chunks,f,indent=4)

print("Chunking completed.")