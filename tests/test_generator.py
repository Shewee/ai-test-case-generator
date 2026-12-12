"""Offline tests: a fake client stands in for Gemini, so no API key is needed."""
import io
import json
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from generator import generate, to_dataframe, to_excel  # noqa: E402

REPLY = {
    "test_cases": [{
        "title": "=Valid login", "type": "Positive", "priority": "High",
        "preconditions": "User is registered",
        "steps": ["Open login page", "Enter valid credentials"],
        "expected_result": "Dashboard opens",
    }],
    "open_questions": ["Is the email case sensitive?"],
}


def fake_client(payload):
    reply = SimpleNamespace(text=json.dumps(payload))
    return SimpleNamespace(models=SimpleNamespace(generate_content=lambda **_: reply))


class GeneratorTests(unittest.TestCase):
    def test_parses_reply_into_table(self):
        frame = to_dataframe(generate("As a user...", fake_client(REPLY)))
        self.assertEqual(frame.loc[0, "ID"], "TC-001")
        self.assertIn("2. Enter valid credentials", frame.loc[0, "Steps"])

    def test_excel_has_both_sheets_and_no_formulas(self):
        data = to_excel(generate("As a user...", fake_client(REPLY)))
        book = load_workbook(io.BytesIO(data))
        self.assertEqual(book.sheetnames, ["Test Cases", "Open Questions"])
        self.assertNotEqual(book["Test Cases"]["B2"].data_type, "f")

    def test_empty_story_is_rejected(self):
        with self.assertRaises(ValueError):
            generate("   ", fake_client(REPLY))

    def test_invalid_type_is_rejected(self):
        bad = json.loads(json.dumps(REPLY))
        bad["test_cases"][0]["type"] = "Random"
        with self.assertRaises(ValueError):
            generate("As a user...", fake_client(bad))


if __name__ == "__main__":
    unittest.main()
