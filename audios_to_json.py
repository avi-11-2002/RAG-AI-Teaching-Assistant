import whisper
import json 
import os

model = whisper.load_model('large-v2')

audios = os.listdir("Audios")

for audio in audios:
    filename = os.path.splitext(audio)[0]
    if "_" in filename:
        number, title = filename.split("_", 1)
    else:
        number = "Unknown"
        title = filename
    result = model.transcribe(audio = f'Audios/{audio}',
                          language = 'hi',
                          task = 'translate',
                          word_timestamps=False)
    print(title)

    if not result["segments"] or not result["text"].strip():
        print(f"Skipping empty transcription: {audio}")
        continue

    chunks = []
    for segment in result["segments"]:
         chunks.append({"number": number, "title":title, "start": segment["start"], "end": segment["end"], "text": segment["text"]})

    chunks_with_metadata = {"chunks": chunks, "text" : result["text"]}

    with open(f"jsons/{audio}.json", 'w') as f:
        json.dump(chunks_with_metadata, f)