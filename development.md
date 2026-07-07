# DEVELOPMENT.md

This document describes the internal architecture and development roadmap.

---

# Current Version

```
v0.1
```

---

# Architecture

```
Browser UI (Gradio)
        │
        ▼
Callbacks
        │
        ▼
Pipeline
        │
        ├─────────────┐
        ▼             ▼
Scene Planner     Image Generator
        │             │
        ▼             ▼
Gemini API      Comfy API
                      │
                      ▼
                 ComfyUI
```

---

# Core Modules

## pipeline.py

Coordinates the entire application.

Responsibilities

- Create project
- Save script
- Plan scenes
- Save scenes
- Generate images

---

## project_manager.py

Responsible for project creation.

Responsibilities

- Create project folder
- Save script
- Save scenes.json
- Generate timestamps

---

## scene_planner.py

Converts a script into structured scenes.

Output

```
Scene
Duration
Narration
Image Description
```

---

## llm.py

Handles Gemini API communication.

Responsibilities

- Send planner prompt
- Receive JSON
- Return parsed scenes

---

## style_loader.py

Loads illustration styles from

```
styles/
```

---

## image_generator.py

Responsible for

- Building prompts
- Calling ComfyAPI
- Saving images
- Updating scenes.json

---

## comfy_api.py

Responsible for

- Loading workflow
- Applying settings
- Queueing prompts
- Waiting for images
- Image validation
- Retry logic

---

# Data Flow

```
Script

↓

Gemini

↓

Scenes

↓

Timestamp Generator

↓

scenes.json

↓

Prompt Builder

↓

ComfyUI

↓

Images

↓

Update scenes.json
```

---

# Generated Scene Format

```json
{
    "scene_id":1,
    "start_time":"00:00:00.000",
    "end_time":"00:00:05.000",
    "duration":5,
    "narration":"...",
    "image_description":"...",
    "image_file":"images/001.png"
}
```

---

# Current Folder Structure

```
youtube-ai/

app.py
pipeline.py
config.py
generation_settings.py

project_manager.py
scene_planner.py
image_generator.py
comfy_api.py
llm.py
style_loader.py

styles/
prompts/
ui/
workflows/

projects/
```

---

# Known Issues

- Occasionally ComfyUI finishes writing the PNG after the application detects it.
- Image validation should wait until the file size stabilizes before verification.
- Some SDXL generations may produce partially cropped outputs depending on the checkpoint and resolution.

---

# Next Milestone (Phase 8)

## Progress System

- Progress bar
- ETA
- Live logs
- Current scene indicator

## Scene Editor

- Edit narration
- Edit prompt
- Regenerate one scene

## Project Browser

- Open existing projects
- Preview images
- Resume interrupted generations

---

# Long-Term Goals

- FLUX support
- Multiple LLM providers
- Multiple workflow support
- LoRA management
- Automatic video assembly
- Subtitle generation
- Voice-over generation
- Motion graphics pipeline
- YouTube-ready export