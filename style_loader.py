# from pathlib import Path


# class StyleLoader:

#     def load(self, style_name):

#         style_path = Path("styles") / f"{style_name}.txt"

#         with open(style_path, "r", encoding="utf-8") as f:
#             return f.read().strip()

from pathlib import Path


class StyleLoader:

    def __init__(self):

        self.styles_folder = Path("styles")

    # --------------------------------------------------

    def load(self, style_name):

        style_path = (
            self.styles_folder
            / f"{style_name}.txt"
        )

        if not style_path.exists():

            raise FileNotFoundError(
                f"Style '{style_name}' not found."
            )

        return style_path.read_text(
            encoding="utf-8"
        ).strip()