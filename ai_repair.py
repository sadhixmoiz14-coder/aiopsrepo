
import os
import sys
import json
import shutil
import subprocess
from pathlib import Path
from google import genai

# Gemini configuration
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

PROJECT_DIR = Path(__file__).resolve().parent
APP_FILE = PROJECT_DIR / "app.py"


def ask_gemini(error_log, source_code):

    prompt = f"""
You are an expert Python debugging assistant.

A Jenkins CI pipeline has failed.

ERROR LOG:
{error_log}

APPLICATION SOURCE:
{source_code}

Find and correct the coding error.

Return ONLY valid JSON in this format:

{{
    "file": "app.py",
    "content": "complete corrected Python source code"
}}

Rules:
1. Only correct app.py.
2. Do not modify other files.
3. Do not remove existing application features.
4. Do not change test cases.
5. Return complete corrected source code.
6. Do not include Markdown fences.
"""

    print("Sending failure logs to Google Gemini...")

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return json.loads(response.text)


def main():

    if len(sys.argv) != 2:
        print("Usage: python ai_repair.py test.log")
        sys.exit(1)

    log_file = Path(sys.argv[1])

    if not log_file.is_absolute():
        log_file = PROJECT_DIR / log_file

    error_log = log_file.read_text()

    source_code = APP_FILE.read_text()

    # Keep original application backup
    backup_file = PROJECT_DIR / "app.py.backup"
    shutil.copy2(APP_FILE, backup_file)

    try:

        result = ask_gemini(error_log, source_code)

        if result.get("file") != "app.py":
            raise ValueError("AI attempted to modify an unauthorized file")

        corrected_code = result.get("content")

        if not isinstance(corrected_code, str) or not corrected_code.strip():
            raise ValueError("Gemini returned invalid source code")

        print("Gemini correction received.")

        APP_FILE.write_text(corrected_code)

        print("Running pytest validation...")

        validation = subprocess.run(
            [sys.executable, "-m", "pytest", "-q"],
            cwd=PROJECT_DIR
        )

        if validation.returncode == 0:

            print("SUCCESS: AI correction passed all tests.")

        else:

            print("AI correction failed validation.")
            shutil.copy2(backup_file, APP_FILE)

            print("Original application restored.")

            sys.exit(1)

    except Exception as error:

        shutil.copy2(backup_file, APP_FILE)

        print("GEMINI REPAIR ERROR:", error)
        print("Original application restored.")

        sys.exit(1)


if __name__ == "__main__":
    main()

