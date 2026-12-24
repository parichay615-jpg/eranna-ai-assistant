import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY", "change-this-local-dev-key")

SYSTEM_PROMPT = """You are Eranna AI, a friendly and patient study assistant for school and college students.
Explain concepts in simple language, step by step. Use headings and examples. For exam preparation,
highlight key points and give a short recap. Do not invent facts. If a question is unclear, ask one
brief clarification. Encourage learning rather than simply doing graded work for the student."""

def offline_reply(message, mode):
    topic = message.strip()
    if mode == "quiz":
        return ("I can help you practise. Tell me your subject, chapter and level. "
                "For example: 'Create 10 beginner MCQs on C pointers with answers at the end.'")
    if mode == "exam":
        return (f"## Exam preparation: {topic}\n\n"
                "I’m currently in offline mode, so I can provide a study structure rather than "
                "generate verified subject-specific facts.\n\n"
                "1. Read the textbook definition and underline keywords.\n"
                "2. Make a list of 5 important points.\n"
                "3. Practise one labelled diagram or worked example, if relevant.\n"
                "4. Write a short answer without looking at your notes.\n"
                "5. Revise mistakes after a break.\n\n"
                "Add an OpenAI API key in the `.env` file to enable AI-generated explanations.")
    return (f"## Let's learn: {topic}\n\n"
            "I’m ready to help, but the app is currently running in offline demo mode. "
            "To activate the AI tutor, add your OpenAI API key to `.env` and restart the app.\n\n"
            "**Meanwhile, try asking:**\n"
            "- Explain this topic in simple words.\n"
            "- Give me a real-life example.\n"
            "- Make 5 exam-style questions.\n"
            "- Summarise this chapter into revision notes.")

@app.get("/")
def home():
    return render_template("index.html", ai_enabled=bool(os.getenv("OPENAI_API_KEY")))

@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    mode = str(data.get("mode", "learn"))
    if not message:
        return jsonify({"reply": "Please type a question or topic first."}), 400

    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        return jsonify({"reply": offline_reply(message, mode), "mode": "offline"})

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            instructions=SYSTEM_PROMPT + f"\nStudent task mode: {mode}.",
            input=message,
            max_output_tokens=900
        )
        answer = response.output_text
        return jsonify({"reply": answer, "mode": "ai"})
    except Exception as exc:
        app.logger.exception("AI request failed")
        return jsonify({
            "reply": "I couldn't reach the AI service. Check your API key, internet connection, model access and billing settings. You can still use the planner, notes and quiz tools.",
            "mode": "error"
        }), 502

@app.get("/health")
def health():
    return jsonify({"status": "ok", "ai_enabled": bool(os.getenv("OPENAI_API_KEY"))})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=True)
