# IT Career Mentor — AI-Powered Career Guidance with RAG

A Python application that helps people explore a career in IT through practical guides, semantic search, and an AI career mentor. This project was developed as a final project for a Python and Agentic AI course.

The application combines a **Streamlit** interface, a **FastAPI** backend, **MySQL** for persistent guide storage, and **ChromaDB** for semantic retrieval using OpenAI embeddings. The AI mentor uses a LangChain agent to retrieve relevant guides before answering questions.

> **Project scope:** An educational, locally run application. It is not presented as a production deployment. This English edition translates the user-facing interface, eight starter guides, documentation, and agent instructions while keeping the underlying database schema, API endpoints, and core application logic compatible with the original project.

## Key features

- Browse IT career guides and filter them by category.
- Add new guides with input validation and duplicate-title checks.
- Delete guides from MySQL and the in-memory semantic index.
- Search for related guides by meaning, with embedding-distance values.
- Chat with an AI mentor that retrieves relevant guide content and shows the supporting sources.
- Continue a conversation using chat history stored in the current Streamlit session.

The eight included guides cover resumes, GitHub portfolios, LinkedIn networking, behavioral and technical interviews, salary negotiation, IT career paths, and the first 90 days in a new job.

## Architecture

```text
                     +-----------------------------+
                     |     Streamlit frontend      |
                     |     s50_ui.py + pages/      |
                     +--------------+--------------+
                                    |
                                  HTTP
                                    |
                     +--------------v--------------+
                     |       FastAPI backend        |
                     |          s50_app.py          |
                     +-----+------------------+----+
                           |                  |
                           |                  +-----------------------+
                           v                                          v
                +----------+---------+                      +---------+---------+
                | MySQL (SQLAlchemy) |                      | LangChain AI agent|
                | persistent guides |                      | OpenAI chat model |
                +----------+---------+                      +---------+---------+
                           |                                          |
                           v                                          v
                +----------+-----------------------------+------------+--+
                | ChromaDB in-memory vector index / semantic search     |
                | OpenAI text-embedding-3-small                         |
                +-------------------------------------------------------+
```

1. The backend creates the database table if necessary, loads the starter guide files when the guide table is empty, and indexes stored guides in an in-memory Chroma collection.
2. The **Semantic Search** page searches the index using `text-embedding-3-small`, then displays matching documents and distances. **A smaller distance indicates a closer match, not a confidence percentage.**
3. The **AI Mentor** uses LangChain and `gpt-4.1-mini` with the `cauta_in_ghiduri` retrieval tool. It is instructed to answer in English using retrieved guides and cite guide titles. This helps ground answers but cannot guarantee correctness.
4. RAG stands for **Retrieval-Augmented Generation**: retrieve relevant source material, then use it as context for the generated response.

## Tech stack

| Area | Technology |
| --- | --- |
| Frontend | Streamlit |
| REST API | FastAPI, Uvicorn |
| Request / response validation | Pydantic |
| Database | MySQL, SQLAlchemy, PyMySQL |
| Semantic index | ChromaDB |
| Embeddings | OpenAI `text-embedding-3-small` |
| AI agent | LangChain and OpenAI `gpt-4.1-mini` |
| Frontend-to-backend communication | Requests |

## Project structure

```text
mentor_ai_rag_english/
├── README.md
├── .gitignore
├── .env.example
├── requirements.txt
├── api_client.py          # Shared HTTP client and error handling
├── s50_app.py             # API endpoints and backend entry point
├── s50_model.py           # Database model, sessions and starter data
├── s50_schema.py          # Pydantic schemas
├── s50_rag.py             # Embeddings, indexing and search
├── s50_agent.py           # AI agent, retrieval tool and system prompt
├── s50_ui.py              # Streamlit navigation entry point
├── pages/
│   ├── guides.py
│   ├── add_guide.py
│   ├── search.py
│   └── mentor.py
└── initial_guides/
    ├── first_it_job_resume.txt
    ├── github_portfolio.txt
    ├── linkedin_networking.txt
    ├── behavioral_interview.txt
    ├── technical_interview.txt
    ├── salary_negotiation.txt
    ├── it_career_paths.txt
    └── first_90_days.txt
```

The descriptive directory and page filenames are now in English. Internal Python identifiers and REST/JSON keys from the existing application are intentionally kept unchanged to reduce regression risk.

## Run locally (Windows PowerShell)

### Prerequisites

- Python 3.10+ with compatible installed package versions.
- A running MySQL server and a user permitted to create tables.
- An OpenAI API key with access to the configured chat and embedding models. OpenAI API usage may incur separate charges.

Run the following commands from the project root (the folder containing `s50_app.py`).

### 1. Create a virtual environment and install packages

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Use `python -m venv .venv` instead of `py` if that is how Python is installed on your system. Package versions are not pinned in this educational repository; dependency updates may require compatibility adjustments.

### 2. Create the MySQL database

In MySQL Workbench or another SQL client, run:

```sql
CREATE DATABASE IF NOT EXISTS mentor_ai_en
CHARACTER SET utf8mb4;
```

**Why use `mentor_ai_en`?** The starter guides are only imported when the guide table is empty. If you reuse the original `curs` database, existing Romanian records will remain and the English starter guides will not replace them. A separate database lets you test the English demo without deleting or changing the original data.

The backend still defaults to database `curs`, user `root`, and `localhost:3306`. Specify `DATABASE_URL` as shown below to select the separate English database.

### 3. Configure credentials in the backend terminal

```powershell
$env:OPENAI_API_KEY="YOUR_OPENAI_API_KEY"
$env:DATABASE_URL="mysql+pymysql://root:YOUR_MYSQL_PASSWORD@localhost:3306/mentor_ai_en"
```

Replace the placeholders on your own machine. Do not commit real credentials. If the password includes characters that have special meaning in URLs, URL-encode them. Alternatively, you can use the legacy `MYSQL_PASSWORD` variable with the default `curs` database:

```powershell
$env:MYSQL_PASSWORD="YOUR_MYSQL_PASSWORD"
```

`DATABASE_URL`, when set, takes precedence over the default connection string. The included `.env.example` is reference documentation; **this code does not automatically load `.env` files.** The PowerShell variables are available to the current terminal and processes started from it.

### 4. Start the FastAPI backend

```powershell
.\.venv\Scripts\python.exe s50_app.py
```

Leave this terminal open. On startup, the backend loads stored guides and rebuilds the Chroma index, which may make embedding API calls.

- API: <http://127.0.0.1:8005>
- Interactive API docs: <http://127.0.0.1:8005/docs>

### 5. Start the Streamlit frontend

Open a **second** PowerShell terminal in the same project directory:

```powershell
.\.venv\Scripts\python.exe -m streamlit run s50_ui.py
```

Open the local URL shown by Streamlit (usually <http://localhost:8501>). Keep the backend and frontend running together.

## API endpoints

The **user interface is in English**, but the original route names, JSON field names, and stored category values remain unchanged for compatibility.

| Method | Endpoint            | Purpose |
| --- |---------------------| --- |
| `GET` | `/guides`           | List guides; optional `categorie` filter |
| `POST` | `/guides`           | Create a guide and add it to the index |
| `DELETE` | `/guides/{guide_id}` | Delete a guide from the database and index |
| `GET` | `/search`           | Semantic search with `intrebare` and optional `n` (1–5) |
| `POST` | `/chat`             | Chat with `mesaj` and optional `istoric` |

Example guide creation request:

```json
{
  "titlu": "Preparing a Technical Project Demo",
  "categorie": "Interviu",
  "continut": "Prepare a concise walkthrough of the application's user interface, API, database, and retrieval process. Explain one implementation challenge and how you solved it."
}
```

The title must be 3–200 characters long, and content must contain at least 50 characters. Valid API category values are `CV si portofoliu`, `Interviu`, `Negociere`, `Roluri IT`, `La job`, and `Altele`. The frontend displays English translations and converts them back to these values when calling the API.

## Suggested demo for an interview

1. Open **Career Guides** and choose **Interviews**.
2. Open **Semantic Search** and ask: `How should I negotiate my first IT salary?`
3. Open **AI Mentor** and ask: `How can I prepare for my first junior Python developer interview?` Expand **Sources** to view retrieved guide content.
4. Ask a follow-up question in the same conversation.
5. Add a guide with a unique title, check that it appears in the list, and delete it.

## Current limitations

- Intended for **local educational use**; it does not provide user authentication or access control.
- MySQL guides persist, but the Chroma index is recreated in memory on every backend restart, which can trigger additional embeddings requests.
- Conversation history is held in the Streamlit session, not persisted to MySQL.
- Semantic search returns the closest available documents with no minimum relevance threshold. An unrelated question can still return a guide.
- The database update and vector-index update are separate operations. A failed index update can temporarily leave them out of sync; restarting the backend rebuilds the index from MySQL.
- The original project has been checked manually for local startup, guide browsing, search, AI responses, and adding/deleting guides. It does not include an automated test suite. This translated edition has been checked for Python syntax and file-path consistency but has not been fully integration-tested against your MySQL/OpenAI setup.
- Existing Romanian guide records are **not** automatically translated. Use a fresh database to load the English starter guides, or translate existing records separately.

## English edition — scope of changes

- Translated the README and all eight initial guides into English.
- Renamed `ghiduri_initiale/` to `initial_guides/` and renamed its text files; updated the seed-file paths accordingly.
- Renamed `s50_pages/` to `pages/`, translated page filenames, and updated Streamlit navigation.
- Renamed `comun.py` to `api_client.py` and updated its import statements.
- Translated UI labels, placeholder text, displayed category labels, error messages, and the AI system prompt / retrieval tool description.
- Preserved the core API routes, request/response keys, MySQL table and column names, stored category values, and retrieval/database logic.

No files in the original GitHub repository are changed by preparing this archive.
