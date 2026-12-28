"""Gemini API integration for ContentForge."""
import os
from google import genai
from google.genai import errors


class ContentGenerator:
    def __init__(self, system_prompt: str):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY was not found. Add it to your .env file. "
                "See README.md for setup instructions."
            )

        self.client = genai.Client(api_key=api_key)
        # Override this in .env if your account uses a different available model.
        self.model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
        self.system_prompt = system_prompt

    def generate(self, prompt: str):
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config={
                    "system_instruction": self.system_prompt,
                    "temperature": 0.8,
                },
            )
            result = (response.text or "").strip()
            if not result:
                print("The model returned an empty response. Please try again.")
                return None
            return result

        except errors.APIError as exc:
            print(f"\nGemini API error: {exc}")
            print("Check your API key, model name, quota and internet connection.")
        except Exception as exc:
            print(f"\nGeneration failed: {exc}")
            print("Please check your internet connection and try again.")
        return None
