# Setup guide (Windows; Mac/Linux differences noted)

Use your personal laptop and personal accounts.

## 1. Install the tools
- Python 3.11 or newer from python.org (tick "Add Python to PATH")
- VS Code
- Git from git-scm.com

Check in a terminal: `python --version` and `git --version`

## 2. Open the project
Unzip it, then in VS Code choose File > Open Folder > `ai-test-case-generator`. Open Terminal > New Terminal.

## 3. Create a virtual environment and install packages
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
Mac/Linux: `source .venv/bin/activate`. If PowerShell blocks activation, use a Command Prompt terminal.

## 4. Run the offline tests
    python -m unittest discover tests
Expected: 4 tests, OK. No API key is needed.

## 5. Add your API key
1. Go to Google AI Studio (aistudio.google.com) and create an API key.
2. Copy `.env.example`, rename the copy to `.env`, and paste your key into it.
Never share this key or commit it. If it leaks, delete it in AI Studio and create a new one.

## 6. Start the app
    streamlit run app.py
A browser page opens. Pick a sample story and click Generate.

If you see a "model not found" or "quota" error, check which models your key can use in AI Studio and change `GEMINI_MODEL` in `.env`.

## 7. Evaluate
Fill in `docs/EVALUATION.md`.

## 8. Push to GitHub
On github.com create an empty repository named `ai-test-case-generator` (no README). Then:

    git init
    git add .
    git status
Check that `.env` is NOT in the list. Then:

    git commit -m "Add AI test case generator"
    git branch -M main
    git remote add origin https://github.com/YOUR-USERNAME/ai-test-case-generator.git
    git push -u origin main

If Git asks who you are, set `git config --global user.name` and `user.email`, then commit again.

## 9. Share
Add a screenshot of the app to the README, then use `docs/LINKEDIN_POST.md`.
