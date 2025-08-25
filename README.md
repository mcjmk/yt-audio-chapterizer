# YT Audio Chapterizer

Generate chapters from audio/video files offline using AI models. 

## What it does

- 🎵 **Transcribes** audio/video files using OpenAI Whisper
- 🔒 **Works offline** - your content stays private and secure

## Quick Start

### Prerequisites

You'll need `ffmpeg` for audio processing:

```bash
# Ubuntu/Debian
sudo apt update && sudo apt install -y ffmpeg

# macOS
brew install ffmpeg

# Windows
choco install ffmpeg
```

### Installation

```bash
git clone https://github.com/mcjmk/yt-audio-chapterizer.git
cd yt-audio-chapterizer
uv sync
```

### Basic Usage

```bash
# Transcribe with default settings
uv run python main.py your-audio.mp3

# Use a more accurate model (slower)
uv run python main.py your-video.mp4 --model small

# Specify output file
uv run python main.py podcast.mp3 --output transcript.txt
```

### Options

- `--model`: Whisper model size (`tiny`, `base`, `small`, `medium`, `large`) - larger = more accurate but slower
- `--device`: Use `cuda` for GPU acceleration (if available)
- `--output`: Output file name (default: `transcript.txt`)