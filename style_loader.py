from pathlib import Path


class StyleLoader:

    def load(self, style_name):

        style_path = Path("styles") / f"{style_name}.txt"

        with open(style_path, "r", encoding="utf-8") as f:
            return f.read().strip()