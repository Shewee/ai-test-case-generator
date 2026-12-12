# AI Test Case Generator

Turns a user story and its acceptance criteria into positive, negative and edge test cases, lists unclear requirements as open questions, and exports everything to Excel.

## Why
Writing first-draft test cases is repetitive. This tool produces a draft that a tester then reviews and corrects. It does not replace that review.

## How it works
User story -> prompt with QA rules -> Gemini API (JSON schema) -> validation with Pydantic -> table -> Excel

## Tech stack
Python, Google Gemini API, Streamlit, Pydantic, pandas, openpyxl

## Run it
See [docs/SETUP_GUIDE.md](docs/SETUP_GUIDE.md).

## Project layout
| Path | Purpose |
|---|---|
| `app.py` | Screen |
| `generator.py` | Prompt, API call, validation, export |
| `stories/` | Made-up sample stories |
| `tests/` | Offline tests (no API key needed) |
| `docs/EVALUATION.md` | How good the output is |

## Limitations
- Output can miss scenarios or add ones the story never asked for. Always review it.
- Needs an internet connection and an API key, and free tier limits apply.
- Use made-up data only. Google may use free tier input to improve its products.

## Next steps
- Import stories from Jira
- Export in a TestRail-friendly format
- Generate Karate feature files from an API spec

## Application Screenshots

### 1. Application Interface
![Application Homepage](screenshots/app_homepage.png)

### 2. AI-Generated Test Cases
![Generated Test Cases](screenshots/generated_test_cases.png)

### 3. Excel Export
![Excel Output](screenshots/excel_output.png)
