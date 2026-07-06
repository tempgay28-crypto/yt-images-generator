# YouTube AI Image Generator - Project Roadmap

## Goal

Input: - Faceless YouTube script - Selected LLM - SDXL workflow in
ComfyUI

Output: - `scenes.json` - Generated images - Image timestamps

------------------------------------------------------------------------

# Overall Workflow

``` text
Script
   │
   ▼
LLM (Scene Planner)
   │
   ▼
Scenes + Duration + Prompt
   │
   ▼
Python calculates timestamps
   │
   ▼
Save scenes.json
   │
   ▼
Generate images through ComfyUI (SDXL)
   │
   ▼
Save images
```

------------------------------------------------------------------------

# Folder Structure

``` text
youtube-ai/

main.py
config.py
llm.py
scene_planner.py
image_generator.py
comfy_api.py

prompts/
    planner.md

workflows/
    sdxl.json

projects/
requirements.txt
```

------------------------------------------------------------------------

# Development Phases

## Phase 1 - Project Setup ✅

### Objective

Create the project structure.

Tasks - Create folders - Virtual environment - Install dependencies -
Configure Git - Verify project runs

Deliverable - Empty but working project

------------------------------------------------------------------------

## Phase 2 - LLM Connection ✅

### Objective

Connect to the chosen LLM.

Tasks - Store API keys - Send prompt - Receive response - Test LLM

Deliverable - `llm.py` working

------------------------------------------------------------------------

## Phase 3 - Scene Planner

### Objective

Convert the script into structured scenes.

Input

``` text
YouTube Script
```

Output

``` json
[
  {
    "scene":1,
    "duration":6,
    "text":"...",
    "image_description":"...",
    "sdxl_prompt":"..."
  }
]
```

Tasks - Create planner prompt - Call LLM - Parse JSON - Save
`scenes.json`

Deliverable - Scene planning works

------------------------------------------------------------------------

## Phase 4 - Timestamp Generator

### Objective

Generate timestamps from durations.

Example

``` text
Scene 1
Duration: 6

Start 00:00
End   00:06
```

Tasks - Read durations - Calculate timestamps - Update `scenes.json`

Deliverable - Every scene has timestamps

------------------------------------------------------------------------

## Phase 5 - ComfyUI Connection

### Objective

Generate one image.

Tasks - Load SDXL workflow - Replace prompt - Send workflow - Receive
image

Deliverable - One generated image

------------------------------------------------------------------------

## Phase 6 - Batch Image Generation

### Objective

Generate every scene automatically.

Loop

``` text
For each scene

↓

Generate image

↓

Save image

↓

Next scene
```

Deliverable - All images generated

------------------------------------------------------------------------

## Phase 7 - Project Output

Project folder

``` text
projects/

project_001/

script.txt

scenes.json

images/

001.png

002.png

003.png
```

Example scene

``` json
{
  "scene":1,
  "start":"00:00",
  "end":"00:06",
  "duration":6,
  "text":"...",
  "image_description":"...",
  "sdxl_prompt":"...",
  "image":"001.png"
}
```

------------------------------------------------------------------------

# Final MVP

Input - Script - LLM selection

Output - Structured scenes - Timestamps - SDXL prompts - Generated
images

No video editing, voice generation, or motion graphics are included in
the MVP.
