# import os
# from dotenv import load_dotenv

# # Load the .env file
# load_dotenv()

# # API Key
# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# # Gemini Model
# # MODEL_NAME = "gemini-2.5-flash"
# # STYLE_NAME = "vector"
# # COMFY_OUTPUT = r"D:\Comfy-Desktop\ComfyUI-Shared\output"

# # Check if API key exists
# if not GEMINI_API_KEY:
#     raise ValueError("GEMINI_API_KEY not found in .env")


# # --------------------------------------------------
# # Input
# # --------------------------------------------------

# INPUT_SCRIPT = "input/script.txt"

# # --------------------------------------------------
# # LLM
# # --------------------------------------------------

# MODEL_NAME = "gemini-2.5-flash"

# # --------------------------------------------------
# # Style
# # --------------------------------------------------

# DEFAULT_STYLE = "vector"

# # --------------------------------------------------
# # Image Generation
# # --------------------------------------------------

# WORKFLOW_FILE = "workflows/sdxl_api.json"

# CHECKPOINT = "sd_xl_base_1.0.safetensors"

# IMAGE_WIDTH = 1024

# IMAGE_HEIGHT = 576

# STEPS = 20

# CFG = 5.5

# SAMPLER = "euler"

# SCHEDULER = "karras"

# # --------------------------------------------------
# # Retry
# # --------------------------------------------------

# MAX_RETRIES = 2


import os
from dotenv import load_dotenv

# ==================================================
# Environment
# ==================================================

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")


# ==================================================
# Application
# ==================================================

APP_NAME = "YouTube AI Image Generator"

VERSION = "1.0"


# ==================================================
# Input
# ==================================================

INPUT_SCRIPT = "input/script.txt"


# ==================================================
# LLM
# ==================================================

LLM_PROVIDER = "gemini"

MODEL_NAME = "gemini-2.5-flash"


# ==================================================
# Prompt Style
# ==================================================

DEFAULT_STYLE = "vector"


# ==================================================
# ComfyUI
# ==================================================

COMFY_URL = "http://127.0.0.1:8188"

WORKFLOW_FILE = "workflows/sdxl_api.json"

COMFY_OUTPUT = r"D:\Comfy-Desktop\ComfyUI-Shared\output"

# ==================================================
# SDXL
# ==================================================

CHECKPOINT = "sd_xl_base_1.0.safetensors"

IMAGE_WIDTH = 1024

IMAGE_HEIGHT = 576

STEPS = 20

CFG = 5.5

SAMPLER = "euler"

SCHEDULER = "karras"


# ==================================================
# Generation
# ==================================================

MAX_RETRIES = 2


# ==================================================
# Output
# ==================================================

PROJECTS_FOLDER = "projects"

OUTPUT_IMAGES_FOLDER = "images"