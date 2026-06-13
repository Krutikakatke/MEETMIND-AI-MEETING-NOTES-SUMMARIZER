from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

GEMINI_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-lite:generateContent"

PROMPTS = {
    "full": lambda t: f"""You are a professional meeting assistant. Analyse this transcript and respond in EXACTLY this format:

**SUMMARY**
Write 2-3 sentences about the meeting purpose and outcome.

**KEY DECISIONS**
- List each major decision made

**ACTION ITEMS**
- [Owner Name] — Task description — Deadline (or TBD if not mentioned)

**KEY DISCUSSION POINTS**
- Main topics discussed¸

**NEXT STEPS**
What happens after this meeting.

Transcript:
{t}""",

    "quick": lambda t: f"""Write a 3-sentence TL;DR summary of this meeting. Be concise and specific. Only 3 sentences, no headers, no bullets.

Transcript:
{t}""",

    "actions": lambda t: f"""Extract ALL action items from this transcript. Format as a numbered list:
1. [Owner] — Task — Deadline
2. [Owner] — Task — Deadline

If no deadline mentioned, write "No deadline specified". Only output the numbered list.

Transcript:
{t}""",

    "email": lambda t: f"""Write a professional follow-up email for this meeting. Start with:
Subject: [subject line]

Then the email body with: meeting context, key decisions, action items with owners, and next steps.

Transcript:
{t}"""
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/summarize", methods=["POST"])
def summarize():
    if not GEMINI_KEY:
        return jsonify({"error": "API key not configured. Check your .env file."}), 500

    data = request.get_json()
    transcript = data.get("transcript", "").strip()
    mode = data.get("mode", "full")

    if not transcript:
        return jsonify({"error": "Transcript is empty."}), 400

    if mode not in PROMPTS:
        return jsonify({"error": "Invalid mode."}), 400

    prompt = PROMPTS[mode](transcript)

    try:
        resp = requests.post(
            f"{GEMINI_URL}?key={GEMINI_KEY}",
            json={
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {"temperature": 0.3, "maxOutputTokens": 1500}
            },
            timeout=30
        )
        resp.raise_for_status()
        result = resp.json()
        text = result["candidates"][0]["content"]["parts"][0]["text"]
        return jsonify({"result": text})

    except requests.exceptions.Timeout:
        return jsonify({"error": "Request timed out. Try again."}), 504
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print("\n✅ MeetMind server running at http://localhost:5050\n")
    app.run(debug=True, port=5050)
