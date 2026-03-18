"""
app.py
------
Flask web application for the Flashcard Generator.
Run: python app.py
Then open: http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify
import json
import os
import re
from groq import Groq

app = Flask(__name__)

GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")
MAX_FLASHCARDS = 15


def generate_flashcards(notes_text: str) -> list:
    if not GROQ_API_KEY:
        raise EnvironmentError("GROQ_API_KEY not set.")

    client = Groq(api_key=GROQ_API_KEY)

    prompt = f"""
You are an expert study assistant.
Read the study notes below and extract the most important concepts as flashcards.

Return ONLY a valid JSON array. No markdown. No explanation. No extra text.
Each object must have exactly these four fields:
  - "question"   : A clear question about the concept
  - "answer"     : A concise answer (1-3 sentences)
  - "topic"      : A short category label
  - "difficulty" : One of "easy", "medium", or "hard"

Generate a maximum of {MAX_FLASHCARDS} flashcards. Focus on quality.

Study Notes:
\"\"\"
{notes_text}
\"\"\"
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    raw = response.choices[0].message.content.strip()
    raw = re.sub(r"^```(?:json)?", "", raw).strip()
    raw = re.sub(r"```$", "", raw).strip()

    return json.loads(raw)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    try:
        data = request.get_json()
        notes = data.get("notes", "").strip()

        if not notes:
            return jsonify({"error": "No notes provided."}), 400

        flashcards = generate_flashcards(notes)

        # Save JSON output
        os.makedirs("output", exist_ok=True)
        with open("output/flashcards_output.json", "w") as f:
            json.dump(flashcards, f, indent=2)

        return jsonify({"flashcards": flashcards})

    except EnvironmentError as e:
        return jsonify({"error": str(e)}), 500
    except json.JSONDecodeError:
        return jsonify({"error": "AI returned invalid response. Please try again."}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/download")
def download():
    try:
        with open("output/flashcards_output.json", "r") as f:
            data = f.read()
        return app.response_class(
            response=data,
            mimetype="application/json",
            headers={"Content-Disposition": "attachment; filename=flashcards_output.json"}
        )
    except FileNotFoundError:
        return jsonify({"error": "No flashcards generated yet."}), 404


if __name__ == "__main__":
    app.run(debug=True)
