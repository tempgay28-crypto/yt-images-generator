import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from image_generator import ImageGenerator

generator = ImageGenerator()

project = Path("projects/project_001")

generator.generate_project(project)