# 📚 Flashcard Generator from Notes

> AI-powered tool that converts study notes into interactive flashcards instantly.

Paste your study notes and this tool automatically extracts key concepts and definitions, saves them as a structured JSON file, and lets you study them in an interactive Q&A format through a web UI.

---

## What This Project Does

Most students spend hours re-reading notes passively without actually testing themselves. This tool solves that by automatically converting any block of study notes into flashcards using AI — in seconds.

You paste your notes → AI reads them → Flashcards are generated → You study interactively with instant feedback and score tracking.

---

## How It Works

1. You provide study notes (paste in UI)
2. The notes are sent to Groq AI (LLaMA 3.3 70B model)
3. AI identifies key concepts, terms and definitions
4. Flashcards are returned as structured JSON
5. You study them one by one in the browser
6. Your score is tracked as you go

---

## Why This Is Useful

- ✅ Saves time converting notes to revision material
- ✅ Forces active recall instead of passive re-reading
- ✅ Works on any subject
- ✅ JSON output can be reused, shared or imported into other tools

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/sharonvsaju/flashcard-generator.git
cd flashcard-generator
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get a free Groq API key
- Visit: https://console.groq.com
- Sign up → Click **API Keys** → **Create API Key**
- Copy the key (starts with `gsk_...`)

### 4. Set your API key
```powershell
$env:GROQ_API_KEY="your_key_here"
```

---

##  How to Run
```bash
python app.py
```
Then open your browser at **http://localhost:5000**

---

## Screenshots

### Web UI — Flashcard Study Session
![Flashcard UI](flashui_1.png)
![Flashcard UI](flashui_2.png)
![Flashcard UI](flashui_3.png)
![Flashcard UI](flashui_4.png)
![Flashcard UI](flashui_5.png)

### JSON Output
![JSON Output](jsonimage.png)

---

## Built With

- **Python 3.10+**
- **Flask** — Web framework
- **Groq API** (LLaMA 3.3 70B) — AI flashcard extraction
- **pytest** — Unit testing

---

## Author

**Sharon V Saju** — M.Tech Student
Built for the Mesanite Summer Internship 2026 selection process.