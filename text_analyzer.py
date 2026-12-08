from dotenv import load_dotenv
load_dotenv()
import os
import sys
from typing import Literal
from google import genai
from google.genai import types
from pydantic import BaseModel, Field


# 1. Define the expected output structure using Pydantic
class TextAnalysis(BaseModel):
    summary: str = Field(
        description="A concise 1-2 sentence summary of the provided text."
    )
    key_points: list[str] = Field(
        description="Exactly 3 main takeaways or key points extracted from the text.",
        min_length=3,
        max_length=3,
    )
    sentiment: Literal["Positive", "Negative", "Neutral"] = Field(
        description="The overall emotional tone of the text."
    )


def analyze_text(text: str) -> TextAnalysis:
    """Sends text to Gemini and returns a structured TextAnalysis object."""
    # Automatically picks up the GEMINI_API_KEY environment variable
    client = genai.Client()

    prompt = (
        "Analyze the following text. Provide a short summary, extract the "
        "3 most important key points, and classify the overall sentiment.\n\n"
        f"Text:\n{text}"
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=TextAnalysis,
            temperature=0.2,  # Low temperature for consistent, factual extraction
        ),
    )

    # Parse the JSON response directly back into our Pydantic model
    return TextAnalysis.model_validate_json(response.text)


def main():
    if not os.environ.get("GEMINI_API_KEY"):
        print("Error: GEMINI_API_KEY environment variable is not set.")
        sys.exit(1)

    print("=== Mini AI Text Analyzer ===")
    print("Paste or type your text below.")
    print("When finished, press Enter, then Ctrl+D (Linux/macOS) or Ctrl+Z + Enter (Windows):\n")

    # Read multi-line input from the user
    user_text = sys.stdin.read().strip()

    if not user_text:
        print("\nNo text provided. Exiting.")
        return

    print("\nAnalyzing text...\n")

    try:
        result = analyze_text(user_text)

        print("-" * 40)
        print(f"SENTIMENT: {result.sentiment}")
        print("-" * 40)
        print(f"\nSUMMARY:\n{result.summary}\n")
        print("KEY POINTS:")
        for idx, point in enumerate(result.key_points, start=1):
            print(f"  {idx}. {point}")
        print("-" * 40)

    except Exception as e:
        print(f"An error occurred during analysis: {e}")


if __name__ == "__main__":
    main()