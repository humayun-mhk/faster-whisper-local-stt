from dotenv import load_dotenv

load_dotenv()  # Load HF_HOME and other settings first

import os
import sounddevice as sd
import soundfile as sf
from faster_whisper import WhisperModel

print("Loading existing Whisper model...")

model = WhisperModel(
    os.getenv("WHISPER_MODEL", "small"),
    device=os.getenv("WHISPER_DEVICE", "cpu"),
    compute_type=os.getenv("WHISPER_COMPUTE_TYPE", "int8"),
    local_files_only=True,  # Never download again
)

print("Model ready. Speak for 8 seconds...")

audio = sd.rec(
    8 * 16000,
    samplerate=16000,
    channels=1,
    dtype="float32",
)

sd.wait()
sf.write("microphone.wav", audio, 16000)

print("Transcribing...")

segments, info = model.transcribe(
    "microphone.wav",
    language=os.getenv("LANGUAGE") or None,
    task=os.getenv("TASK", "transcribe"),
    beam_size=1,
    vad_filter=True,
    condition_on_previous_text=False,
)

print(f"\nLanguage: {info.language}\n")

for segment in segments:
    print(segment.text.strip())