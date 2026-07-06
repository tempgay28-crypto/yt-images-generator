# import json
# import urllib.request
# from pathlib import Path


# class ComfyAPI:

#     def __init__(self):

#         self.server = "http://127.0.0.1:8188"

#         workflow_path = Path("workflows/sdxl_api.json")

#         with open(workflow_path, "r", encoding="utf-8") as f:
#             self.workflow = json.load(f)

#     def generate(self, prompt):

#         workflow = self.workflow.copy()

#         # Positive Prompt
#         workflow["6"]["inputs"]["text"] = prompt

#         payload = json.dumps({
#             "prompt": workflow
#         }).encode("utf-8")

#         request = urllib.request.Request(
#             self.server + "/prompt",
#             data=payload,
#             headers={"Content-Type": "application/json"}
#         )

#         response = urllib.request.urlopen(request)

#         result = json.loads(response.read())

#         print(result)

#         return result
###########################################################################################
# import json
# import urllib.request
# from pathlib import Path


# class ComfyAPI:

#     def __init__(self):

#         print("Loading workflow...")

#         self.server = "http://127.0.0.1:8188"

#         workflow_path = Path("workflows/sdxl_api.json")

#         print("Workflow path:", workflow_path.resolve())

#         with open(workflow_path, "r", encoding="utf-8") as f:
#             self.workflow = json.load(f)

#         print("Workflow loaded successfully!")

#     def generate(self, prompt):

#         print("Preparing workflow...")

#         workflow = self.workflow.copy()

#         workflow["6"]["inputs"]["text"] = prompt

#         print("Sending request to ComfyUI...")

#         payload = json.dumps({
#             "prompt": workflow
#         }).encode("utf-8")

#         request = urllib.request.Request(
#             self.server + "/prompt",
#             data=payload,
#             headers={"Content-Type": "application/json"}
#         )

#         response = urllib.request.urlopen(request)

#         print("Response received!")

#         result = json.loads(response.read())

#         print(result)

#         return result
##########################################################################################
# import json
# import time
# import urllib.request
# from pathlib import Path

# from config import COMFY_OUTPUT


# class ComfyAPI:

#     def __init__(self):

#         self.server = "http://127.0.0.1:8188"

#         workflow_path = Path("workflows/sdxl_api.json")

#         with open(workflow_path, "r", encoding="utf-8") as f:
#             self.workflow = json.load(f)

#     def generate(self, prompt, filename_prefix):

#         import copy
#         import random

#         workflow = copy.deepcopy(self.workflow)

#         workflow["3"]["inputs"]["seed"] = random.randint(0, 2**32)

#         # Positive Prompt Node
#         workflow["9"]["inputs"]["filename_prefix"] = filename_prefix

#         payload = json.dumps({
#             "prompt": workflow
#         }).encode("utf-8")

#         request = urllib.request.Request(
#             self.server + "/prompt",
#             data=payload,
#             headers={"Content-Type": "application/json"}
#         )

#         response = urllib.request.urlopen(request)

#         import time

#         result = self.queue_prompt(workflow)

#         print(result)

#         start_time = time.time()

#         print("Waiting for image file...")

#         return self.wait_for_file(
#             filename_prefix,
#             start_time
#         )

#     def wait_for_file(
#         self,
#         filename_prefix,
#         start_time
#     ):

#         output_folder = Path(COMFY_OUTPUT)

#         project_name = filename_prefix.split("/")[0]
#         image_prefix = filename_prefix.split("/")[1]

#         project_folder = output_folder / project_name

#         while True:

#             files = list(
#                 project_folder.glob(f"{image_prefix}*.png")
#             )

#             for file in files:

#                 # Ignore old files
#                 if file.stat().st_mtime > start_time:

#                     print(f"Found new image: {file.name}")

#                     return file.name

#             time.sleep(0.5)
#############################################################################################
import copy
import json
import random
import time
import urllib.request
from pathlib import Path

from config import COMFY_OUTPUT


class ComfyAPI:

    def __init__(self):

        # ComfyUI Server
        self.server = "http://127.0.0.1:8188"

        # Load workflow only once
        workflow_path = Path("workflows/sdxl_api.json")

        with open(workflow_path, "r", encoding="utf-8") as f:
            self.workflow = json.load(f)

        print("✓ Comfy workflow loaded.")

    # -------------------------------------------------------------

    def generate(self, prompt, filename_prefix):

        """
        Generates one image and returns the filename.
        """

        workflow = copy.deepcopy(self.workflow)

        # Random seed every generation
        workflow["3"]["inputs"]["seed"] = random.randint(
            0,
            2**32
        )

        # Positive prompt
        workflow["6"]["inputs"]["text"] = prompt

        # Output filename
        workflow["9"]["inputs"]["filename_prefix"] = filename_prefix

        # Count files BEFORE generation
        before_count = self.count_images(filename_prefix)

        print(f"Images before: {before_count}")

        # Send workflow
        payload = json.dumps({
            "prompt": workflow
        }).encode("utf-8")

        request = urllib.request.Request(
            self.server + "/prompt",
            data=payload,
            headers={
                "Content-Type": "application/json"
            }
        )

        response = urllib.request.urlopen(request)

        result = json.loads(
            response.read()
        )

        print("Prompt queued.")

        print(result)

        # Wait until a new image appears
        filename = self.wait_for_new_image(
            filename_prefix,
            before_count
        )

        return filename

    # -------------------------------------------------------------

    def count_images(self, filename_prefix):

        """
        Counts images having the same filename prefix.
        """

        project_name = filename_prefix.split("/")[0]
        image_prefix = filename_prefix.split("/")[1]

        folder = (
            Path(COMFY_OUTPUT)
            / project_name
        )

        folder.mkdir(
            parents=True,
            exist_ok=True
        )

        files = list(
            folder.glob(f"{image_prefix}*.png")
        )

        return len(files)

    # -------------------------------------------------------------

    def wait_for_new_image(
        self,
        filename_prefix,
        before_count
    ):

        """
        Wait until image count increases.
        """

        project_name = filename_prefix.split("/")[0]
        image_prefix = filename_prefix.split("/")[1]

        folder = (
            Path(COMFY_OUTPUT)
            / project_name
        )

        print("Waiting for image...")

        while True:

            files = sorted(
                folder.glob(f"{image_prefix}*.png"),
                key=lambda f: f.stat().st_mtime
            )

            if len(files) > before_count:

                newest = files[-1]

                print(f"✓ Image created: {newest.name}")

                return newest.name

            time.sleep(0.5)