from dotenv import load_dotenv

load_dotenv()  # Load .env before importing Whisper

import os
import sys
from pathlib import Path
from faster_whisper import WhisperModel


audio_path = sys.argv[1] if len(sys.argv) > 1 else "audio.mp3"

if not Path(audio_path).exists():
    raise FileNotFoundError(f"Audio not found: {audio_path}")

device = os.getenv("WHISPER_DEVICE", "cpu")
compute_type = os.getenv("WHISPER_COMPUTE_TYPE", "int8")
language = os.getenv("LANGUAGE") or None
task = os.getenv("TASK", "transcribe")

print("Loading Whisper model...")

model = WhisperModel(
    os.getenv("WHISPER_MODEL", "small"),
    device=device,
    compute_type=compute_type,
)

print("Transcribing...")

segments, info = model.transcribe(
    audio_path,
    language=language,
    task=task,
    vad_filter=True,
    condition_on_previous_text=False,
)

print(f"\nLanguage: {info.language}\n")

for segment in segments:
    print(f"[{segment.start:.1f}s - {segment.end:.1f}s] {segment.text}")