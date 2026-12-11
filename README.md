# FAQ Chatbot

A lightweight AI-powered FAQ chatbot for small businesses. It answers customer questions using your own FAQs and business information, and politely says when it doesn't know instead of making things up.

## Features

- Answers based only on your FAQ file (no invented prices or policies)
- Edit FAQs in a simple JSON file, no code changes needed
- Browser chat interface (Streamlit) and a terminal version
- Remembers the last few messages, so follow-up questions work
- API key kept in a local `.env` file, never in the code

## Setup

Requires Python 3.9+ and an OpenAI API key.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=your-key-here
```

### Using a different provider

The app uses the official OpenAI Python library, so it also works with any OpenAI-compatible API by setting `OPENAI_BASE_URL` and `OPENAI_MODEL` in `.env`. See `.env.example` for a Google Gemini example.

## Run

Browser chat:

```bash
streamlit run app.py
```

Terminal chat:

```bash
python cli.py
```

## Customising the FAQs

Edit `data/faqs.json`:

- `business`: name, description, address, contact details and opening hours
- `faqs`: a list of `{"question": "...", "answer": "..."}` items

Restart the app after editing. To use a different file, set `FAQ_FILE` in `.env`.

## Project structure

```
chatbot.py        Core logic: loads FAQs, builds the prompt, calls the OpenAI API
app.py            Browser chat interface (Streamlit)
cli.py            Terminal chat interface
data/faqs.json    Business info and FAQs (sample: a coffee shop)
```

## How it works

All FAQs are included in the prompt with instructions to answer only from that content. This is simple and cheap for small FAQ sets (up to roughly a few hundred entries). For a larger knowledge base, the next step would be embedding-based search to send only the most relevant FAQs with each question.
