# import json
# from pathlib import Path

# from comfy_api import ComfyAPI
# from style_loader import StyleLoader


# class ImageGenerator:

#     def __init__(self):

#         self.comfy = ComfyAPI()

#         self.style = StyleLoader().load()

#     def generate_project(self, project_folder):

#         scenes_file = project_folder / "scenes.json"

#         with open(scenes_file, "r", encoding="utf-8") as f:

#             scenes = json.load(f)

#         print(f"Loaded {len(scenes)} scenes")

#         scene = scenes[0]

#         final_prompt = (
#             self.style
#             + ", "
#             + scene["image_description"]
#         )

#         print("=" * 80)
#         print(final_prompt)
#         print("=" * 80)

#         filename = self.comfy.generate(
#             prompt=final_prompt,
#             filename_prefix="project_001/001"
#         )

#         print("Generated:", filename)
##########################################################################################
# import json

# from comfy_api import ComfyAPI
# from style_loader import StyleLoader
# import shutil
# from pathlib import Path

# from config import COMFY_OUTPUT


# class ImageGenerator:

#     def __init__(self):

#         self.comfy = ComfyAPI()
#         self.style = StyleLoader()

#     # ----------------------------------------------------------

#     def generate_project(self, project):

#         scenes_path = project / "scenes.json"

#         with open(scenes_path, "r", encoding="utf-8") as f:
#             scenes = json.load(f)

#         print(f"\nLoaded {len(scenes)} scenes\n")

#         style = self.style.load("vector")

#         total = len(scenes)

#         for index, scene in enumerate(scenes):

#             print("=" * 80)
#             print(f"Scene {index+1}/{total}")
#             print("=" * 80)

#             prompt = (
#                 style
#                 + ", "
#                 + scene["image_description"]
#             )

#             filename_prefix = (
#                 f"{project.name}/{scene['scene_id']:03d}"
#             )

#             filename = self.comfy.generate(
#                 prompt,
#                 filename_prefix
#             )
            
#             source = (
#                 Path(COMFY_OUTPUT)
#                 / project.name
#                 / filename
#             )

#             destination_folder = (
#                 project
#                 / "images"
#             )

#             destination_folder.mkdir(
#                 exist_ok=True
#             )

#             destination = (
#                 destination_folder
#                 / f"{scene['scene_id']:03d}.png"
#             )

#             shutil.copy2(
#                 source,
#                 destination
#             )

#             scene["image_file"] = f"images/{scene['scene_id']:03d}.png"

#             print(f"Saved image: {filename}")

#         with open(scenes_path, "w", encoding="utf-8") as f:
#             json.dump(
#                 scenes,
#                 f,
#                 indent=4,
#                 ensure_ascii=False
#             )

#         print("\n")
#         print("=" * 80)
#         print("✓ Project Finished")
#         print("=" * 80)

##############################################################################################

# import json
# import shutil
# from pathlib import Path

# from comfy_api import ComfyAPI
# from style_loader import StyleLoader

# from config import (
#     DEFAULT_STYLE,
#     COMFY_OUTPUT
# )


# class ImageGenerator:

#     def __init__(self):

#         self.comfy = ComfyAPI()
#         self.style_loader = StyleLoader()

#     # --------------------------------------------------

#     def load_scenes(self, project):

#         scenes_path = project / "scenes.json"

#         with open(scenes_path, "r", encoding="utf-8") as f:
#             return json.load(f)

#     # --------------------------------------------------

#     def save_scenes(self, project, scenes):

#         scenes_path = project / "scenes.json"

#         with open(scenes_path, "w", encoding="utf-8") as f:
#             json.dump(
#                 scenes,
#                 f,
#                 indent=4,
#                 ensure_ascii=False
#             )

#     # --------------------------------------------------

#     def build_prompt(self, scene):

#         style = self.style_loader.load(DEFAULT_STYLE)

#         return (
#             style
#             + ", "
#             + scene["image_description"]
#         )

#     # --------------------------------------------------

#     def save_image(self, project, scene, generated_filename):

#         source = (
#             Path(COMFY_OUTPUT)
#             / project.name
#             / generated_filename
#         )

#         destination_folder = project / "images"
#         destination_folder.mkdir(exist_ok=True)

#         destination = (
#             destination_folder
#             / f"{scene['scene_id']:03d}.png"
#         )

#         shutil.copy2(
#             source,
#             destination
#         )

#         scene["image_file"] = (
#             f"images/{scene['scene_id']:03d}.png"
#         )

#         print(f"✓ Saved {destination.name}")

#     # --------------------------------------------------

#     def generate_project(self, project):

#         scenes = self.load_scenes(project)

#         print(f"\nLoaded {len(scenes)} scenes")

#         total = len(scenes)

#         for index, scene in enumerate(scenes):

#             print("\n" + "=" * 70)
#             print(
#                 f"Generating Scene {index + 1}/{total}"
#             )
#             print("=" * 70)

#             prompt = self.build_prompt(scene)

#             filename_prefix = (
#                 f"{project.name}/{scene['scene_id']:03d}"
#             )

#             generated_filename = self.comfy.generate(
#                 prompt,
#                 filename_prefix
#             )

#             self.save_image(
#                 project,
#                 scene,
#                 generated_filename
#             )

#         self.save_scenes(
#             project,
#             scenes
#         )

#         print("\n" + "=" * 70)
#         print("✓ All images generated successfully.")
#         print("=" * 70)

import json
import shutil
from pathlib import Path

from comfy_api import ComfyAPI
from style_loader import StyleLoader

from config import COMFY_OUTPUT


class ImageGenerator:

    def __init__(self):

        self.comfy = ComfyAPI()
        self.style_loader = StyleLoader()

    # --------------------------------------------------

    def load_scenes(self, project):

        scenes_path = project / "scenes.json"

        with open(scenes_path, "r", encoding="utf-8") as f:
            return json.load(f)

    # --------------------------------------------------

    def save_scenes(self, project, scenes):

        scenes_path = project / "scenes.json"

        with open(scenes_path, "w", encoding="utf-8") as f:

            json.dump(
                scenes,
                f,
                indent=4,
                ensure_ascii=False,
            )

    # --------------------------------------------------

    def build_prompt(self, scene, settings):

        style_prompt = self.style_loader.load(
            settings.style
        )

        return (
            style_prompt
            + ", "
            + scene["image_description"]
        )

    # --------------------------------------------------

    def save_image(
        self,
        project,
        scene,
        generated_filename,
    ):

        source = (
            Path(COMFY_OUTPUT)
            / project.name
            / generated_filename
        )

        destination_folder = (
            project
            / "images"
        )

        destination_folder.mkdir(
            exist_ok=True
        )

        destination = (
            destination_folder
            / f"{scene['scene_id']:03d}.png"
        )

        shutil.copy2(
            source,
            destination,
        )

        scene["image_file"] = (
            f"images/{scene['scene_id']:03d}.png"
        )

        print(f"✓ Saved {destination.name}")

    # --------------------------------------------------

    def generate_project(
        self,
        project,
        settings,
    ):

        scenes = self.load_scenes(project)

        print(f"\nLoaded {len(scenes)} scenes")

        total = len(scenes)

        for index, scene in enumerate(scenes):

            print("\n" + "=" * 70)
            print(
                f"Generating Scene {index + 1}/{total}"
            )
            print("=" * 70)

            prompt = self.build_prompt(
                scene,
                settings,
            )

            filename_prefix = (
                f"{project.name}/{scene['scene_id']:03d}"
            )

            generated_filename = self.comfy.generate(
                prompt=prompt,
                filename_prefix=filename_prefix,
                settings=settings,
            )

            self.save_image(
                project,
                scene,
                generated_filename,
            )

        self.save_scenes(
            project,
            scenes,
        )

        print("\n" + "=" * 70)
        print("✓ All images generated successfully.")
        print("=" * 70)