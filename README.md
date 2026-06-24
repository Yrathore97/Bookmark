# Bookmarks

A FastAPI-based Python web application that lets users search for Wikipedia articles, save favourites, and auto-tag them with relevant categories using **Google Gemini AI** (via LangChain). Users can view their saved articles and edit the AI-generated tags at any time.

---

## Features

- 🔐 **User Authentication** — JWT-based signup & login
- 🔍 **Wikipedia Search** — search articles by keyword
- 🤖 **AI Auto-tagging** — Gemini generates 5 relevant tags per article
- 💾 **Save Articles** — persisted per-user in a database
- ✏️ **Edit Tags** — update AI-generated tags manually

---

## Quick Start (Local Setup)

### Prerequisites

- Python 3.10 or higher
- A free Google Gemini API key → [Get it here](https://aistudio.google.com/) *(click "Get API Key")*

That's it. No database to install — SQLite is used by default and is built into Python.

---

### Step 1 — Clone the repository

```bash
git clone <repo-url>
cd Bookmarks-main
```

### Step 2 — Create a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install dependencies

```bash
cd api
pip install -r requirements.txt
```

### Step 4 — Configure environment variables

```bash
# Copy the template
cp .env.example .env        # macOS / Linux
copy .env.example .env      # Windows
```

Open `.env` and fill in **only two values**:

```env
LLM_API_KEY=your_gemini_api_key_here   # from https://aistudio.google.com/
SECRET_KEY=any-long-random-string       # e.g. run: python -c "import secrets; print(secrets.token_hex(32))"
```

Everything else (Wikipedia URL, model name, algorithm, token expiry) has sensible defaults and can be left as-is.

> **Using CockroachDB or PostgreSQL instead of SQLite?**  
> Set `DATABASE_URL` in your `.env` — e.g. `DATABASE_URL=postgresql://user:pass@localhost:5432/bookmarkdb`

### Step 5 — Run the application

```bash
# Make sure you're inside the api/ directory
uvicorn main:app --reload
```

### Step 6 — Open the interactive API docs

Visit **[http://localhost:8000/docs](http://localhost:8000/docs)** in your browser.

The database file (`bookmarks.db`) is created automatically on first startup.

---

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/signup` | Register a new user |
| `POST` | `/token` | Login and get a JWT token |

### Articles (all require Bearer token)

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/search/{keyword}` | Search Wikipedia, auto-tag, and save results |
| `GET` | `/list_articles` | List all saved articles for the current user |
| `PUT` | `/edit_tags/{articleid}` | Update tags for a saved article |

---

## Application Flow

1. **Signup** — create an account with username + password
2. **Login** — receive a JWT access token via `POST /token`
3. **Authenticate** — use the token as a `Bearer` header on all other requests
4. **Search** — `GET /search/{keyword}` fetches from Wikipedia and calls Gemini to generate tags
5. **List** — `GET /list_articles` returns all your saved articles with tags
6. **Edit** — `PUT /edit_tags/{id}` lets you update tags for any article

---

## System Architecture

```mermaid
graph TD
    A[User] --> B[FastAPI Backend]
    B --> C[Wikipedia API]
    B --> D[Gemini Pro API via LangChain]
    B --> E[SQLite / CockroachDB / PostgreSQL]
    B --> F[JWT Authentication]
```

---

## Project Structure

```
api/
├── main.py            # App entry point
├── connection.py      # Database engine + session
├── settings.py        # Config loaded from .env
├── requirements.txt   # Python dependencies
├── .env.example       # Environment variable template
├── auth/
│   ├── routes.py      # /signup and /token endpoints
│   └── utils.py       # JWT creation & validation
├── models/
│   ├── schema.py      # SQLAlchemy ORM models (User, Article)
│   └── pydantic.py    # Pydantic request models
└── search/
    ├── routes.py      # /search, /list_articles, /edit_tags
    └── search.py      # Wikipedia fetch + Gemini tag generation
```

---

## Environment Variables Reference

| Variable | Required | Default | Description |
|---|---|---|---|
| `LLM_API_KEY` | ✅ Yes | — | Google Gemini API key |
| `SECRET_KEY` | ✅ Yes | — | JWT signing secret |
| `DATABASE_URL` | ❌ No | `sqlite:///./bookmarks.db` | Database connection string |
| `WIKIPEDIA_API_URL` | ❌ No | `https://en.wikipedia.org/w/api.php` | Wikipedia endpoint |
| `LLM_MODEL` | ❌ No | `gemini-1.5-flash` | Gemini model name |
| `ALGORITHM` | ❌ No | `HS256` | JWT algorithm |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | ❌ No | `30` | Token lifetime in minutes |
