# ContentForge – Prompt-Powered Content Generator

Week 2 project for the SkillMe Remote Generative AI Internship.

ContentForge is a Python command-line application powered by the Gemini API. It generates social media captions, X (Twitter) posts and blog outlines using reusable prompt templates. It also stores generated content in a JSON history file.

## Features

- Three content types: captions, tweets and blog outlines.
- Shared system prompt for consistent writing behaviour.
- Parameterised prompt templates in `prompts.py`.
- Few-shot examples in the tweet prompt.
- Compare tweet output with and without few-shot examples.
- In-memory content history with timestamps.
- JSON persistence: history is loaded on startup and saved after each generation and on exit.
- Regenerate the last request with an extra instruction.
- Basic API and input error handling.
- API key loaded securely from `.env` (not committed to GitHub).

## Project structure

```text
contentforge_week2/
├── main.py
├── prompts.py
├── generator.py
├── history.py
├── history.json
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- A Gemini API key
- Internet connection

## Setup (Windows / Git Bash)

1. Open the project folder:

```bash
cd /d/skillMe_projects/project_01
```

2. Create and activate a virtual environment:

```bash
uv venv
source .venv/Scripts/activate
```

3. Install dependencies:

```bash
uv pip install -r requirements.txt
```

4. Create your environment file:

```bash
cp .env.example .env
```

Open `.env` and replace `your_gemini_api_key_here` with your own key. Never share or commit this file.

5. Run the application:

```bash
python main.py
```

## Menu

```text
1) Generate captions
2) Generate a tweet
3) Generate a blog outline
4) View history
5) Regenerate last request
6) Compare tweet prompting (without vs. with examples)
7) Quit
```

## Few-shot prompting experiment

Choose option 6 and enter one topic. ContentForge sends two prompts:
- Zero-shot: asks for a tweet without examples.
- Few-shot: includes two short example topic/tweet pairs.

Compare the output for conciseness, format, tone and whether it follows the 280-character limit. Model output can vary between runs, so examples guide the model but do not guarantee identical results.

## History format

Each history item contains:
- `type`: content type
- `topic`: user topic
- `output`: generated content
- `timestamp`: local timezone-aware ISO timestamp

The app reads `history.json` when it starts and saves each successful generation immediately.

## Model configuration

The default model is set through `GEMINI_MODEL` in `.env`. If that model is not available to your API key, replace it with a model currently listed as available in your Google AI Studio account. Do not put the API key in source code.

## Troubleshooting

- **Missing API key:** check that `.env` exists in the project root and contains `GEMINI_API_KEY=...`.
- **Model not found / 404:** set `GEMINI_MODEL` to a model available to your API account.
- **Quota / 429:** check your API quota and try again later.
- **Import error:** activate the virtual environment and run `uv pip install -r requirements.txt`.

## GitHub submission

```bash
git add .
git commit -m "Complete ContentForge Week 2 prompt templates and history"
git push
```

Before pushing, confirm `.env` is ignored and never upload your real API key.

## Internship submission checklist

- [ ] Captions generate correctly.
- [ ] Tweet generates within the requested format.
- [ ] Blog outline contains a title and 4–6 sections.
- [ ] Few-shot and zero-shot outputs have been compared.
- [ ] History remains after restarting the app.
- [ ] Regenerate produces adjusted content.
- [ ] README and screenshots/demo are ready.
- [ ] GitHub repository is pushed.
- [ ] LinkedIn post is published and its URL is submitted on SkillMe.
# contentforge_week2
