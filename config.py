import os
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

# API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini Model
MODEL_NAME = "gemini-2.5-flash"
STYLE_NAME = "vector"
COMFY_OUTPUT = r"D:\Comfy-Desktop\ComfyUI-Shared\output"

# Check if API key exists
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")