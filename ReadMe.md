# YouTube AI Image Generator

An AI-powered pipeline that converts a faceless YouTube script into a fully structured project containing timed scenes and AI-generated illustrations using Gemini + ComfyUI (SDXL).

---

# Features

- AI scene planning using Google Gemini
- Automatic scene segmentation
- Scene duration estimation
- Automatic timestamp generation
- Detailed image descriptions
- SDXL prompt generation
- ComfyUI integration
- Batch image generation
- Automatic project creation
- Browser-based interface (Gradio)
- Dynamic style loading
- Dynamic checkpoint loading
- Configurable image generation settings
- Automatic image validation and retry

---

# Workflow

```
Script
    │
    ▼
Gemini
(Scene Planning)
    │
    ▼
Scene JSON
(Duration + Narration + Image Description)
    │
    ▼
Timestamp Generator
    │
    ▼
scenes.json
    │
    ▼
Prompt Builder
    │
    ▼
ComfyUI (SDXL)
    │
    ▼
Generated Images
    │
    ▼
Project Folder
```

---

# Example Project Structure

```
projects/

project_001/

│── script.txt
│── scenes.json
│
└── images/
    ├── 001.png
    ├── 002.png
    ├── 003.png
    └── ...
```

---

# Technologies

- Python
- Google Gemini
- ComfyUI
- SDXL
- Gradio
- Pillow

---

# Current Status

## Completed

- Foundation
- LLM Integration
- Scene Planning
- Timestamp Generator
- Prompt Engine
- Image Generation
- ComfyUI API
- Batch Image Generation
- Browser UI

Current Version

```
v0.1
```

---

# Installation

Clone the repository

```bash
git clone <repo-url>
cd youtube-ai
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env`

```
GEMINI_API_KEY=YOUR_KEY
```

Run

```bash
python app.py
```

---

# Current Features

✔ Create projects automatically

✔ Save original script

✔ Generate scenes.json

✔ Calculate timestamps

✔ Generate prompts

✔ Generate SDXL images

✔ Automatic retries

✔ Browser UI

✔ Select Gemini model

✔ Select illustration style

✔ Select checkpoint

✔ Configure

- Width
- Height
- Steps
- CFG
- Sampler
- Scheduler

without editing code.

---

# Roadmap

## Phase 8

- Live progress bar
- Live logs
- ETA
- Cancel generation

## Phase 9

- Scene editor
- Prompt editor
- Regenerate one scene

## Phase 10

- Project browser
- Open previous projects
- Re-render selected scenes

## Future

- FLUX support
- LoRA support
- Video generation
- Subtitle generation
- Voice generation

---

# License

MIT License