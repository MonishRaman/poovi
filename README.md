# 🌸 Poovi — Personal AI Operating System

**Poovi** is a personal AI operating system that understands your conversations, knowledge base, persistent memories, goals, and strategic plans — proactively helping you accomplish things.

---

## 🌟 Architecture Overview

```text
                         ┌─────────────────────┐
                         │       USER          │
                         │                     │
                         │ Chat / Voice / Files│
                         │ Tasks / Goals       │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │    POOVI FRONTEND   │
                         │                     │
                         │ React 19 + Vite 8   │
                         │ Dashboard (5 Views) │
                         │ Chat with Citations │
                         │ Knowledge RAG       │
                         │ Goals & Planner     │
                         │ Persistent Memory   │
                         │ Cognitive Brain     │
                         └──────────┬──────────┘
                                    │
                              REST / SSE Stream
                                    │
                                    ▼
                    ┌─────────────────────────────┐
                    │        FASTAPI API          │
                    │                             │
                    │ Auth & Users                │
                    │ Conversations (REST)        │
                    │ Chat & SSE Streaming        │
                    │ Knowledge (Upload & Search) │
                    │ Memory Management           │
                    │ Goals & AI Planner          │
                    │ Cognitive Brain Snapshot    │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                    ┌─────────────────────────────┐
                    │      COGNITIVE LAYER        │
                    │                             │
                    │ Decision Engine             │
                    │ Tool Orchestrator           │
                    │ Context Engine & Ranking    │
                    │ Prompt Boundary Protection  │
                    │ AI Orchestrator             │
                    └──────────────┬──────────────┘
                                   │
              ┌────────────────────┼─────────────────────┐
              │                    │                     │
              ▼                    ▼                     ▼
       ┌────────────┐       ┌────────────┐       ┌────────────┐
       │ Knowledge  │       │  Memory    │       │  Planner   │
       │   Engine   │       │  Engine    │       │   Engine   │
       └─────┬──────┘       └─────┬──────┘       └─────┬──────┘
             │                    │                     │
             ▼                    ▼                     ▼
       PDFs/Notes           Preferences             Goals
       Text Chunks          Personal Facts          Milestones
       768-d Vectors        Learned Rules           Action Tasks
       pgvector DB          PostgreSQL              PostgreSQL
```

---

## 🚀 Running the Project

### Prerequisites

- **Python**: 3.10+ (virtualenv created at `backend/.venv`)
- **Node.js**: 18+ (tested on Node 20 / 22)
- **Database**: PostgreSQL with `pgvector` enabled (configured in `.env`)

---

### Step 1: Start the Backend (FastAPI)

Open a terminal:

```powershell
cd d:\poovi\backend
.\.venv\Scripts\activate
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

- API Base: `http://localhost:8000`
- Interactive Swagger Docs: `http://localhost:8000/docs`
- Health Check: `http://localhost:8000/api/v1/health`

---

### Step 2: Start the Frontend (React 19 + Vite)

Open a second terminal:

```powershell
cd d:\poovi\frontend\web
npm install
npm run dev
```

- Web App: `http://localhost:5173`
- The Vite dev server automatically proxies `/api` calls to `http://127.0.0.1:8000`.

---

## 💻 Frontend Views

Once running, navigate to `http://localhost:5173`:

1. **Landing Page**: Overview with one-click access to dashboard or login.
2. **Authentication (`/login`)**: Switch between Sign In and Create Account (JWT bearer tokens stored securely).
3. **Dashboard (`/dashboard`)**:
   - **💬 AI Assistant**: Context-grounded conversation with real-time SSE token streaming, tool execution badges, and expandable verified source citations (showing document name, chunk index, similarity score, and excerpt).
   - **📚 Knowledge Base**: Drag-and-drop file upload (`.pdf`, `.txt`, `.md`), vector indexing status badges, storage metrics, and an interactive Semantic Search tester.
   - **🎯 Goals & Planner**: Create goals, trigger the **AI Planner** to generate structured milestones and tasks, and click on tasks to toggle their completion status.
   - **🧠 Memory Engine**: View, add, categorize, and delete persistent facts and user preferences with 1–5 star importance levels.
   - **⚡ Cognitive Brain**: Visualizes the AI's internal model of the user (role, technical level, current focus, learning style, communication preference, and core ambitions).

---

## 🔌 Core API Endpoints

| Category | Method | Endpoint | Description |
| :--- | :--- | :--- | :--- |
| **Auth** | `POST` | `/api/v1/auth/register` | Register new user account |
| **Auth** | `POST` | `/api/v1/auth/login` | Log in and receive JWT bearer token |
| **User** | `GET` | `/api/v1/users/me` | Current authenticated user profile |
| **Chat** | `POST` | `/api/v1/chat` | Send message, get grounded response with citations & actions |
| **Chat** | `POST` | `/api/v1/chat/stream` | Real-time SSE streaming (`metadata`, `chunk`, `done`, `error`) |
| **Conversations** | `GET / POST` | `/api/v1/conversations` | List user conversations or create new one |
| **Conversations** | `GET / PATCH / DELETE` | `/api/v1/conversations/{id}` | Read message history, rename, or delete |
| **Knowledge** | `POST` | `/api/v1/knowledge/upload` | Upload PDF/document, chunk, and generate 768-d vector embeddings |
| **Knowledge** | `GET / DELETE` | `/api/v1/knowledge/documents` | List uploaded documents with stats, or delete document + chunks |
| **Knowledge** | `POST` | `/api/v1/knowledge/search` | Direct semantic search against vector embeddings |
| **Goals** | `GET / POST` | `/api/v1/goals` | List or create user goals |
| **Goals** | `GET / PATCH / DELETE` | `/api/v1/goals/{id}` | Get goal details, update progress/status, or delete |
| **Planner** | `GET` | `/api/v1/planner` | List user action plans with milestones and tasks |
| **Planner** | `POST` | `/api/v1/planner/{goal_id}` | AI generates structured multi-phase execution plan |
| **Planner** | `PATCH` | `/api/v1/planner/tasks/{task_id}` | Update task completion status or title |
| **Memory** | `GET / POST` | `/api/v1/memories` | List or create persistent user memories |
| **Memory** | `PUT / DELETE` | `/api/v1/memories/{id}` | Update or delete persistent memory |
| **Brain** | `GET` | `/api/v1/brain` | Retrieve or construct user cognitive snapshot |

---

## 🛡️ Security & Grounding

- **Strict User Isolation**: All SQL queries and pgvector similarity searches filter strictly by `user_id`. No cross-user data leakage.
- **Untrusted Document Boundary**: Retrieved document chunks are enclosed within protected boundaries (`## RETRIEVED KNOWLEDGE (UNTRUSTED USER DOCUMENTS)`) to prevent prompt injection and guarantee anti-hallucinatory grounding.
- **Failover AI Architecture**: The `GeminiProvider` automatically fails over from `gemini-flash-latest` to `gemini-flash-lite-latest` in the event of upstream rate limits or service interruptions.
- **CORS Configured**: FastAPI is equipped with CORS middleware to enable smooth communication across web and mobile clients.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
