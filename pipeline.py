# from config import INPUT_SCRIPT

# from project_manager import ProjectManager
# from scene_planner import ScenePlanner
# from image_generator import ImageGenerator


# class Pipeline:

#     def __init__(self):

#         self.manager = ProjectManager()
#         self.planner = ScenePlanner()
#         self.generator = ImageGenerator()

#     # --------------------------------------------------

#     def load_script(self):

#         with open(
#             INPUT_SCRIPT,
#             "r",
#             encoding="utf-8"
#         ) as f:

#             return f.read()

#     # --------------------------------------------------

#     def run(self):

#         print("=" * 60)
#         print("YouTube AI Image Generator")
#         print("=" * 60)

#         # --------------------------------------------------
#         # Create Project
#         # --------------------------------------------------

#         print("\n[1/4] Creating Project...")

#         project = self.manager.create_project()

#         print(f"✓ Project: {project.name}")

#         # --------------------------------------------------
#         # Read Script
#         # --------------------------------------------------

#         print("\n[2/4] Reading Script...")

#         script = self.load_script()

#         self.manager.save_script(
#             project,
#             script
#         )

#         print("✓ Script saved")

#         # --------------------------------------------------
#         # Scene Planning
#         # --------------------------------------------------

#         print("\n[3/4] Planning Scenes...")

#         scenes = self.planner.plan(
#             script
#         )

#         scenes = self.manager.add_timestamps(
#             scenes
#         )

#         self.manager.save_scenes(
#             project,
#             scenes
#         )

#         print(f"✓ {len(scenes)} scenes planned")

#         # --------------------------------------------------
#         # Image Generation
#         # --------------------------------------------------

#         print("\n[4/4] Generating Images...")

#         self.generator.generate_project(
#             project
#         )

#         # --------------------------------------------------
#         # Finished
#         # --------------------------------------------------

#         print("\n" + "=" * 60)
#         print("✓ PROJECT COMPLETED")
#         print("=" * 60)

#         return project

from project_manager import ProjectManager
from scene_planner import ScenePlanner
from image_generator import ImageGenerator


class Pipeline:

    def __init__(self):

        self.manager = ProjectManager()
        self.planner = ScenePlanner()
        self.generator = ImageGenerator()

    # ----------------------------------------------------------

    def run(
        self,
        script,
        settings,
    ):

        print("=" * 60)
        print("YouTube AI Image Generator")
        print("=" * 60)

        # --------------------------------------------------
        # Create Project
        # --------------------------------------------------

        print("\n[1/4] Creating Project...")

        project = self.manager.create_project()

        print(f"✓ Project: {project.name}")

        # --------------------------------------------------
        # Save Script
        # --------------------------------------------------

        print("\n[2/4] Saving Script...")

        self.manager.save_script(
            project,
            script,
        )

        print("✓ Script saved")

        # --------------------------------------------------
        # Scene Planning
        # --------------------------------------------------

        print("\n[3/4] Planning Scenes...")

        scenes = self.planner.plan(script)

        scenes = self.manager.add_timestamps(scenes)

        self.manager.save_scenes(
            project,
            scenes,
        )

        print(f"✓ {len(scenes)} scenes planned")

        # --------------------------------------------------
        # Image Generation
        # --------------------------------------------------

        print("\n[4/4] Generating Images...")

        self.generator.generate_project(
            project=project,
            settings=settings,
        )

        # --------------------------------------------------
        # Finish
        # --------------------------------------------------

        print("\n" + "=" * 60)
        print("✓ PROJECT COMPLETED")
        print("=" * 60)

        return project