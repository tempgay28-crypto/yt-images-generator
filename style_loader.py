from pathlib import Path
from config import STYLE_NAME


class StyleLoader:

    def __init__(self):

        self.style_path = Path("styles") / f"{STYLE_NAME}.txt"

    def load(self):

        return self.style_path.read_text(
            encoding="utf-8"
        ).strip()