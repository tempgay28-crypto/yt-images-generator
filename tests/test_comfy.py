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

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from comfy_api import ComfyAPI

api = ComfyAPI()

filename = api.generate(
    prompt="A happy orange cat",
    filename_prefix="project_001/001"
)

print()

print("Generated Image:")

print(filename)