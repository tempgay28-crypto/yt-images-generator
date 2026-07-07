# import json
# from pathlib import Path

# from llm import LLM


# class ScenePlanner:

#     def __init__(self):
#         self.llm = LLM()

#     def load_prompt(self):

#         prompt = Path("prompts/planner.md").read_text(
#             encoding="utf-8"
#         )

#         return prompt

#     def plan(self, script):

#         prompt = self.load_prompt()

#         prompt = prompt.replace(
#             "{{SCRIPT}}",
#             script
#         )

#         response = self.llm.generate(prompt)

#         # scenes = json.loads(response)
#         print(type(response))
#         print(response)

#         scenes = json.loads(response)

#         return scenes


import json
from pathlib import Path

from llm import LLM


class ScenePlanner:

    def __init__(self):

        self.llm = LLM()

        self.prompt_path = (
            Path("prompts")
            / "planner.md"
        )

    # --------------------------------------------------

    def load_prompt(self):

        return self.prompt_path.read_text(
            encoding="utf-8"
        )

    # --------------------------------------------------

    def build_prompt(
        self,
        script
    ):

        prompt = self.load_prompt()

        return prompt.replace(
            "{{SCRIPT}}",
            script
        )

    # --------------------------------------------------

    def plan(
        self,
        script
    ):

        prompt = self.build_prompt(
            script
        )

        response = self.llm.generate(
            prompt
        )

        try:

            scenes = json.loads(
                response
            )

        except json.JSONDecodeError:

            print("\n========== INVALID JSON ==========\n")
            print(response)
            print("\n==============================\n")

            raise

        return scenes