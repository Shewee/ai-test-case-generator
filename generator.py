"""Turn a user story into structured test cases using the Gemini API."""
import io
import os
from typing import Literal

import pandas as pd
from pydantic import BaseModel

DEFAULT_MODEL = "gemini-3.5-flash-lite"

PROMPT = """You are a senior QA engineer. Write test cases for the user story below.

Rules:
- Cover positive, negative and edge (boundary) scenarios.
- For every numeric limit, test just below, at, and just above it.
- Use only rules stated in the story. Do not invent limits or messages.
- If something is unclear or missing, list it in open_questions instead of guessing.
- Each step must be a single concrete action.

User story:
{story}
"""


class TestCase(BaseModel):
    title: str
    type: Literal["Positive", "Negative", "Edge"]
    priority: Literal["High", "Medium", "Low"]
    preconditions: str
    steps: list[str]
    expected_result: str


class TestSuite(BaseModel):
    test_cases: list[TestCase]
    open_questions: list[str]


def generate(story: str, client=None) -> TestSuite:
    """Send the story to the model and return validated test cases."""
    if not story.strip():
        raise ValueError("Please enter a user story first.")
    if client is None:
        from google import genai  # imported here so tests run without it

        if not os.getenv("GEMINI_API_KEY"):
            raise ValueError("GEMINI_API_KEY is missing. Add it to your .env file.")
        client = genai.Client()

    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", DEFAULT_MODEL),
        contents=PROMPT.format(story=story.strip()),
        config={
            "response_mime_type": "application/json",
            "response_schema": TestSuite,
        },
    )
    return TestSuite.model_validate_json(response.text)


def to_dataframe(suite: TestSuite) -> pd.DataFrame:
    rows = [
        {
            "ID": f"TC-{i:03d}",
            "Title": tc.title,
            "Type": tc.type,
            "Priority": tc.priority,
            "Preconditions": tc.preconditions,
            "Steps": "\n".join(f"{n}. {s}" for n, s in enumerate(tc.steps, 1)),
            "Expected Result": tc.expected_result,
        }
        for i, tc in enumerate(suite.test_cases, 1)
    ]
    return pd.DataFrame(rows)


def _safe(value):
    """Stop Excel from treating model output as a formula."""
    if isinstance(value, str) and value.startswith(("=", "+", "-", "@")):
        return "'" + value
    return value


def to_excel(suite: TestSuite) -> bytes:
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        to_dataframe(suite).map(_safe).to_excel(writer, index=False, sheet_name="Test Cases")
        questions = pd.DataFrame({"Open Questions": suite.open_questions}).map(_safe)
        questions.to_excel(writer, index=False, sheet_name="Open Questions")
    return buffer.getvalue()
