# from llm import LLM


# def main():

#     print("=" * 50)
#     print("YouTube AI Image Generator")
#     print("=" * 50)

#     llm = LLM()

#     while True:

#         prompt = input("\nYou: ")

#         if prompt.lower() == "exit":
#             print("Goodbye!")
#             break

#         print("\nThinking...\n")

#         response = llm.generate(prompt)

#         print("AI:")
#         print(response)


# if __name__ == "__main__":
#     main()


from scene_planner import ScenePlanner

planner = ScenePlanner()

script = """
Imagine waking up tomorrow and realizing
you've wasted ten years of your life.

Most people think failure is losing.

They're wrong.

Failure is never trying.
"""

scenes = planner.plan(script)

print(scenes)