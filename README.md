# Neural Voice Engine

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Whisper](https://img.shields.io/badge/ASR-Faster_Whisper-orange)
![Ollama](https://img.shields.io/badge/LLM-Ollama-black)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red)
![CI](https://github.com/tharukakaru/neural-voice-engine/actions/workflows/ci.yml/badge.svg)

A local conversational voice AI prototype combining speech
recognition, language model inference and speech synthesis.

## Features

- Faster Whisper speech recognition
- Automatic language detection
- CPU INT8 inference
- Local Qwen language model integration
- Conversation memory
- Text-to-speech synthesis
- Browser microphone recording
- Audio file uploads
- Interactive Streamlit dashboard
- Automated unit tests
- GitHub Actions CI

## Architecture

```mermaid
flowchart TD
    A[Microphone or Audio File] --> B[Faster Whisper]
    B --> C[Transcription]
    C --> D[Ollama and Qwen]
    D --> E[AI Response]
    E --> F[Speech Synthesis]
    F --> G[Audio Playback]
```

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python 3.12 |
| Speech recognition | Faster Whisper Tiny |
| Audio decoding | PyAV 18.1.1 |
| Speech synthesis | pyttsx3 |
| Language model | Qwen 2.5 1.5B |
| Inference server | Ollama |
| Dashboard | Streamlit |
| Testing | unittest |

## Installation

```bash
git clone https://github.com/tharukakaru/neural-voice-engine.git
cd neural-voice-engine
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

```bash
pip install -r requirements.txt
ollama pull qwen2.5:1.5b
```

Install and start Ollama separately.

The Whisper model downloads automatically on first use.

## Run Dashboard

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

Open http://127.0.0.1:8501

## Run Voice Demo

```bash
python demo.py
```

## Run Tests

```bash
python -m unittest discover -v
```

## Limitations

- Experimental local voice AI prototype.
- Speech synthesis uses operating-system voices.
- Recognition accuracy varies by language and audio quality.
- Conversation processing is turn-based, not real-time streaming.
- Comprehensive speech benchmarks are not yet available.
- Primarily developed for Windows.

## Roadmap

- Neural text-to-speech
- Streaming speech recognition
- Voice activity detection
- Sinhala speech integration
- Real-time conversational audio
- Word error rate benchmarking
- REST API
