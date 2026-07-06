from scene_planner import ScenePlanner
from project_manager import ProjectManager

script = """
Imagine waking up tomorrow and realizing
you've wasted ten years of your life.

Most people think failure is losing.

They're wrong.

Failure is never trying.
"""

planner = ScenePlanner()

project = ProjectManager()

print("Planning scenes...")

scenes = planner.plan(script)

print(f"{len(scenes)} scenes found.")

project_folder = project.create_project()

project.save_script(project_folder, script)

scenes = project.add_timestamps(scenes)

project.save_scenes(project_folder, scenes)

print()

print("Project created successfully!")

print(project_folder)