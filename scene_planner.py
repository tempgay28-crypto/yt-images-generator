import json
from pathlib import Path

from llm import LLM


class ScenePlanner:

    def __init__(self):
        self.llm = LLM()

    def load_prompt(self):

        prompt = Path("prompts/planner.md").read_text(
            encoding="utf-8"
        )

        return prompt

    def plan(self, script):

        prompt = self.load_prompt()

        prompt = prompt.replace(
            "{{SCRIPT}}",
            script
        )

        response = self.llm.generate(prompt)

        # scenes = json.loads(response)
        print(type(response))
        print(response)

        scenes = json.loads(response)

        return scenes