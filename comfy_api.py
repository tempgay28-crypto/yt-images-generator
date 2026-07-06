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
import json
import time
import urllib.request
from pathlib import Path

from config import COMFY_OUTPUT


class ComfyAPI:

    def __init__(self):

        self.server = "http://127.0.0.1:8188"

        workflow_path = Path("workflows/sdxl_api.json")

        with open(workflow_path, "r", encoding="utf-8") as f:
            self.workflow = json.load(f)

    def generate(self, prompt):

        workflow = self.workflow.copy()

        # Positive Prompt Node
        workflow["6"]["inputs"]["text"] = prompt

        payload = json.dumps({
            "prompt": workflow
        }).encode("utf-8")

        request = urllib.request.Request(
            self.server + "/prompt",
            data=payload,
            headers={"Content-Type": "application/json"}
        )

        response = urllib.request.urlopen(request)

        result = json.loads(response.read())

        prompt_id = result["prompt_id"]

        print(f"Prompt ID: {prompt_id}")

        return self.wait_for_image(prompt_id)

    def wait_for_image(self, prompt_id):

        print("Waiting for ComfyUI...")

        while True:

            url = f"{self.server}/history/{prompt_id}"

            try:

                response = urllib.request.urlopen(url)

                history = json.loads(response.read())

                if prompt_id not in history:
                    time.sleep(1)
                    continue

                outputs = history[prompt_id]["outputs"]

                for node in outputs.values():

                    if "images" in node:

                        image = node["images"][0]

                        filename = image["filename"]

                        print(f"Finished: {filename}")

                        return filename

            except Exception:
                pass

            time.sleep(1)