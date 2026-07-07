# # from google import genai
# # from config import GEMINI_API_KEY, MODEL_NAME


# # class LLM:
# #     def __init__(self):
# #         self.client = genai.Client(api_key=GEMINI_API_KEY)

# #     def generate(self, prompt: str) -> str:
# #         """
# #         Send a prompt to Gemini and return the response.
# #         """
# #         response = self.client.models.generate_content(
# #             model=MODEL_NAME,
# #             contents=prompt,
# #             config={
# #                 "response_mime_type": "application/json"
# #             }
# #         )

# from google import genai
# from config import GEMINI_API_KEY, MODEL_NAME


# class LLM:
#     def __init__(self):
#         self.client = genai.Client(api_key=GEMINI_API_KEY)

#     def generate(self, prompt):

#         response = self.client.models.generate_content(
#             model=MODEL_NAME,
#             contents=prompt,
#             config={
#                 "response_mime_type": "application/json"
#             }
#         )

#         print("\n========== RESPONSE.TEXT ==========")
#         print(repr(response.text))
#         print("===================================\n")

#         return response.text

from google import genai

from config import (
    GEMINI_API_KEY,
    MODEL_NAME
)


class LLM:

    def __init__(self):

        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

    # --------------------------------------------------

    def generate(self, prompt):

        try:

            response = self.client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config={
                    "response_mime_type": "application/json"
                }
            )

            if response.text is None:

                raise RuntimeError(
                    "Gemini returned an empty response."
                )

            return response.text

        except Exception as e:

            print("\n")
            print("=" * 60)
            print("LLM ERROR")
            print("=" * 60)
            print(e)
            print("=" * 60)

            raise