# AI CRM HCP Module — Log Interaction Screen

An AI-first CRM screen for pharmaceutical field representatives to log, edit,
save, retrieve, and summarize their interactions with Healthcare Professionals
(HCPs) — driven entirely through a conversational AI assistant instead of
manual form entry.

## How it works

The screen is split into two panels:

- **Left panel** — a structured interaction form (HCP name, date, products
  discussed, sentiment, brochures shared, notes, AI-generated summary).
- **Right panel** — an AI chat assistant.

You never type directly into the left form. Instead, you describe the
interaction in plain English in the chat (e.g. *"Today I met Dr. Smith and
discussed Product X. The sentiment was positive and I shared brochures."*),
and an AI agent extracts the relevant fields and fills the form for you
automatically. You can also ask the agent to edit specific fields, save the
interaction, retrieve past interactions, or generate a short summary — all
through natural conversation.

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | React + Redux Toolkit (Vite) |
| Backend | Python + FastAPI |
| AI agent framework | LangGraph |
| LLM provider | Groq (`llama-3.1-8b-instant` / `llama-3.3-70b-versatile`) |
| Database | PostgreSQL (via SQLAlchemy) |
| Font | Google Inter |

## The AI agent

A LangGraph `StateGraph` manages the conversation: the agent node calls the
Groq LLM with the conversation history, the LLM decides which tool (if any)
to call, and LangGraph routes to a `ToolNode` to execute it. The tool's
result is fed back to the agent, which replies to the user in natural
language and returns the updated form state to the frontend.

### Tools implemented

1. **`log_interaction`** — Extracts HCP name, date, products discussed,
   sentiment, and brochure status from a free-text message using the LLM,
   and populates the form.
2. **`edit_interaction`** — Updates only the specific fields mentioned in a
   follow-up message, leaving everything else unchanged.
3. **`save_interaction`** — Permanently saves the current interaction draft
   to the PostgreSQL database.
4. **`retrieve_interaction`** — Looks up previously saved interactions,
   optionally filtered by HCP name.
5. **`generate_summary`** — Produces a short, human-readable summary of the
   current interaction draft.

## Project structure

```
AI-CRM-HCP/
├── backend/
│   ├── app/
│   │   ├── main.py        # FastAPI app entrypoint
│   │   ├── routes.py       # /chat endpoint
│   │   ├── graph.py        # LangGraph agent + tool routing
│   │   ├── tools.py        # The 5 LangGraph tools
│   │   ├── agent.py        # LLM-based field extraction
│   │   ├── llm.py          # Groq LLM + tool binding
│   │   ├── models.py       # SQLAlchemy Interaction model
│   │   └── database.py     # DB connection setup
│   ├── create_tables.py    # Creates the Postgres table
│   ├── requirements.txt
│   └── .env                # GROQ_API_KEY (not committed)
└── frontend/
    ├── src/
    │   ├── components/
    │   │   ├── InteractionForm.jsx   # Left panel form
    │   │   └── AIChat.jsx            # Right panel chat
    │   ├── pages/Home.jsx            # Split-screen layout
    │   └── store/                    # Redux slice + store
    └── package.json
```

## Setup & run instructions

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL running locally
- A Groq API key ([console.groq.com](https://console.groq.com))

### 1. Backend setup

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file inside `backend/` with:
```
GROQ_API_KEY=your_groq_api_key_here
```

Update the database connection details in `app/database.py` to match your
local PostgreSQL setup, then create the table:

```bash
python create_tables.py
```

Start the backend server:
```bash
uvicorn app.main:app --reload --port 8000
```

### 2. Frontend setup

In a new terminal:
```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.

### 3. Try it out

In the chat panel, type something like:
```
Today I met Dr. Smith and discussed Product X. The sentiment was positive and I shared brochures.
```
Watch the left form populate automatically. Then try:
```
Sorry, the name was actually Dr. John, and the sentiment was negative.
```
to see only those fields update. You can also ask it to save, retrieve past
interactions, or summarize the current one.

## Notes

- Conversation history is currently kept in-memory on the backend (per
  server process) for simplicity — a production version would key this by
  user/session ID.
- This project was built as a technical assessment task focused on
  demonstrating a real LangGraph-driven agentic workflow rather than a
  hardcoded/mocked integration.
