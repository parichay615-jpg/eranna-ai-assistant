# Eranna AI Student Assistant

A beginner-friendly student web app with an optional real AI tutor.

## Features
- AI tutor: explanations, examples and revision support.
- Exam preparation prompts: revision plans, 5-mark/10-mark answer formats and important questions.
- Quick practice quiz with score.
- Study planner and personal notes saved in the browser.
- Responsive layout for laptop and phone.

## Run on Windows 11
1. Extract `Eranna_AI_Student_Assistant.zip`.
2. Open the extracted folder in VS Code.
3. Open Terminal → New Terminal.
4. Run these commands one at a time:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
copy .env.example .env
py app.py
```

If PowerShell blocks activation, skip the activation command and run:
`.\.venv\Scripts\python.exe -m pip install -r requirements.txt`
then:
`.\.venv\Scripts\python.exe app.py`

5. Open `http://127.0.0.1:5000` in Chrome or Edge.

## Enable real AI
1. Create an API key from your AI provider account.
2. Open `.env` in VS Code and replace `put_your_api_key_here` with your key.
3. Save the file and restart the app.
4. Keep `.env` private. Never upload it to GitHub or share your key. API usage may cost money and requires provider access/billing.

Without a key, the app still runs in offline demo mode; the AI tutor returns guidance prompts rather than generated subject answers.

## Open from your phone
For testing on the same Wi-Fi, run `py app.py` and open `http://YOUR-COMPUTER-LAN-IP:5000` on your phone. Both devices must be on the same network, and Windows Firewall may ask permission. For public access, deploy the Flask app to a Python-capable host; do not expose the development server as a production service.

## Data and limitations
Planner tasks and notes are stored in the current browser's local storage. Clearing browser data can erase them. This starter does not include student accounts, cloud sync, file upload, or automatic syllabus alignment.
