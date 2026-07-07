# import json
# from pathlib import Path


# class ProjectManager:

#     def __init__(self):
#         self.projects_folder = Path("projects")
#         self.projects_folder.mkdir(exist_ok=True)

#     def create_project(self):

#         existing = sorted(self.projects_folder.glob("project_*"))

#         project_number = len(existing) + 1

#         project_folder = self.projects_folder / f"project_{project_number:03d}"

#         project_folder.mkdir()

#         (project_folder / "images").mkdir()

#         return project_folder

#     def save_script(self, project_folder, script):

#         with open(project_folder / "script.txt", "w", encoding="utf-8") as f:
#             f.write(script)

#     def seconds_to_timestamp(self, seconds):

#         hours = int(seconds // 3600)
#         minutes = int((seconds % 3600) // 60)
#         secs = seconds % 60

#         return f"{hours:02}:{minutes:02}:{secs:06.3f}"

#     def add_timestamps(self, scenes):

#         current = 0.0

#         for index, scene in enumerate(scenes):

#             duration = float(scene["duration"])

#             scene["scene_id"] = index + 1

#             scene["start_time"] = self.seconds_to_timestamp(current)

#             current += duration

#             scene["end_time"] = self.seconds_to_timestamp(current)

#             scene["image_file"] = None

#             if "scene" in scene:
#                 del scene["scene"]

#             if "text" in scene:
#                 scene["narration"] = scene.pop("text")

#         return scenes

#     def save_scenes(self, project_folder, scenes):

#         with open(project_folder / "scenes.json", "w", encoding="utf-8") as f:

#             json.dump(
#                 scenes,
#                 f,
#                 indent=4,
#                 ensure_ascii=False
#             )

import json

from pathlib import Path


class ProjectManager:

    def __init__(self):

        self.projects_folder = Path("projects")

        self.projects_folder.mkdir(
            exist_ok=True
        )

    # --------------------------------------------------

    def create_project(self):

        existing = sorted(
            self.projects_folder.glob("project_*")
        )

        number = len(existing) + 1

        project = (
            self.projects_folder
            / f"project_{number:03d}"
        )

        project.mkdir()

        (
            project
            / "images"
        ).mkdir()

        return project

    # --------------------------------------------------

    def save_script(
        self,
        project,
        script
    ):

        (
            project
            / "script.txt"
        ).write_text(
            script,
            encoding="utf-8"
        )

    # --------------------------------------------------

    def seconds_to_timestamp(
        self,
        seconds
    ):

        hours = int(seconds // 3600)

        minutes = int(
            (seconds % 3600) // 60
        )

        secs = seconds % 60

        return (
            f"{hours:02}:"
            f"{minutes:02}:"
            f"{secs:06.3f}"
        )

    # --------------------------------------------------

    def add_timestamps(
        self,
        scenes
    ):

        current = 0.0

        for i, scene in enumerate(scenes):

            duration = float(
                scene["duration"]
            )

            scene["scene_id"] = i + 1

            scene["start_time"] = (
                self.seconds_to_timestamp(
                    current
                )
            )

            current += duration

            scene["end_time"] = (
                self.seconds_to_timestamp(
                    current
                )
            )

            scene["image_file"] = None

            if "scene" in scene:
                del scene["scene"]

            if "text" in scene:

                scene["narration"] = (
                    scene.pop("text")
                )

        return scenes

    # --------------------------------------------------

    def save_scenes(
        self,
        project,
        scenes
    ):

        with open(
            project / "scenes.json",
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                scenes,
                f,
                indent=4,
                ensure_ascii=False
            )