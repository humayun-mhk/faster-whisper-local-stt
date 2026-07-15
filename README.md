# Faster Whisper Speech-to-Text

A lightweight local speech-to-text project built with
[`faster-whisper`](https://github.com/SYSTRAN/faster-whisper). It can transcribe
an existing audio file or record speech from a microphone and transcribe it
with a locally cached Whisper model.

## Features

- Transcribe common audio and video formats from the command line
- Record and transcribe 8 seconds of microphone audio
- Automatic spoken-language detection when `LANGUAGE` is empty
- Optional transcription or English translation
- Voice activity detection (VAD) to reduce silent sections
- CPU and GPU configuration through environment variables
- Local Hugging Face model caching

## Project files

| File | Purpose |
| --- | --- |
| `transcribe.py` | Transcribes an audio file and prints timestamped segments |
| `microphone.py` | Records microphone audio to `microphone.wav` and transcribes it |
| `.env` | Local runtime configuration; may contain secrets and should not be committed |
| `models/` | Locally cached Whisper model files |
| `audio/` | Sample or input audio files |

## Requirements

- Python 3.9 or newer
- A working microphone for `microphone.py`
- FFmpeg may be useful for inspecting or converting media, although
  `faster-whisper` decodes supported files through PyAV

Install the Python dependencies:

```bash
python -m pip install faster-whisper python-dotenv sounddevice soundfile
```

On some systems, `sounddevice` also requires PortAudio to be installed.

## Configuration

Create a `.env` file in the project root:

```env
HF_HOME=./models
WHISPER_MODEL=small
WHISPER_DEVICE=cpu
WHISPER_COMPUTE_TYPE=int8
LANGUAGE=
TASK=transcribe
```

Configuration options:

- `HF_HOME`: directory used for the downloaded model cache
- `WHISPER_MODEL`: model name such as `tiny`, `base`, `small`, `medium`, or
  `large-v3`
- `WHISPER_DEVICE`: `cpu` or `cuda`
- `WHISPER_COMPUTE_TYPE`: `int8` is a good CPU default; GPU setups commonly use
  `float16`
- `LANGUAGE`: language code such as `en` or `ur`; leave empty for automatic
  detection
- `TASK`: `transcribe` to preserve the spoken language or `translate` to
  translate speech into English
- `HF_TOKEN`: optional Hugging Face access token; do not commit it

## Usage

### Transcribe an existing file

```bash
python transcribe.py path/to/audio.mp3
```

If no path is supplied, the script uses `audio.mp3`:

```bash
python transcribe.py
```

Example output:

```text
Language: en

[0.0s - 3.4s] Hello, this is a transcription test.
```

The first run can download the selected model into `HF_HOME` if it is not
already cached.

### Record from the microphone

First run `transcribe.py` once, or otherwise ensure the selected model is
already available in the local cache. Then run:

```bash
python microphone.py
```

The script records mono audio at 16 kHz for 8 seconds, saves it as
`microphone.wav`, and prints the transcription. It uses
`local_files_only=True`, so it will not download a missing model.

## Privacy

Transcription runs locally after the model has been downloaded. Audio files and
recordings remain on the machine unless you upload or share them separately.
Keep `.env`, model caches, generated recordings, and private audio out of source
control.

## Suggested `.gitignore`

```gitignore
.env
__pycache__/
*.py[cod]
.venv/
venv/
models/
microphone.wav
```

Add private or large sample audio patterns as appropriate before publishing the
repository.
