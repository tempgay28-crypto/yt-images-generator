# from project_manager import ProjectManager
# from scene_planner import ScenePlanner
# from image_generator import ImageGenerator
# from config import INPUT_SCRIPT

# def main():

#     print("=" * 60)
#     print("YouTube AI Image Generator")
#     print("=" * 60)

#     # --------------------------------------------------
#     # Initialize Modules
#     # --------------------------------------------------

#     manager = ProjectManager()
#     planner = ScenePlanner()
#     generator = ImageGenerator()

#     # --------------------------------------------------
#     # Create Project
#     # --------------------------------------------------

#     print("\n[1/4] Creating Project...")

#     project = manager.create_project()

#     print(f"✓ Project: {project.name}")

#     # --------------------------------------------------
#     # Read Input Script
#     # --------------------------------------------------

#     print("\n[2/4] Reading Script...")

#     with open("input/script.txt", "r", encoding="utf-8") as f:
#         script = f.read()

#     manager.save_script(project, script)

#     print("✓ Script saved")

#     # --------------------------------------------------
#     # Scene Planning
#     # --------------------------------------------------

#     print("\n[3/4] Planning Scenes...")

#     scenes = planner.plan(script)

#     scenes = manager.add_timestamps(scenes)

#     manager.save_scenes(project, scenes)

#     print(f"✓ {len(scenes)} scenes planned")

#     # --------------------------------------------------
#     # Image Generation
#     # --------------------------------------------------

#     print("\n[4/4] Generating Images...")

#     generator.generate_project(project)

#     # --------------------------------------------------
#     # Finish
#     # --------------------------------------------------

#     print("\n" + "=" * 60)
#     print("✓ PROJECT COMPLETED")
#     print("=" * 60)


# if __name__ == "__main__":
#     main()

from pipeline import Pipeline


def main():

    pipeline = Pipeline()

    pipeline.run()


if __name__ == "__main__":
    main()