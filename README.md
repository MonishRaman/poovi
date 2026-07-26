# Poovi — Personal Intelligence Platform

**Poovi** is an AI-powered personal intelligence platform and long-term companion designed to remember a user's journey, manage memories and identity profiles, break down goals, and provide tailored AI reasoning and assistance over time.

---

## 🌟 Overview & Product Vision

Unlike traditional transactional AI chat interfaces, **Poovi** maintains persistent cognitive context about the user. By combining structured long-term memory, identity profiles, goal tracking, and dynamic context snapshots, Poovi acts as a personal co-pilot for self-improvement and progress tracking.

### Core Pillars

1. **Persistent Memory & Context**: Remembers personal details, preferences, key moments, and decisions across sessions.
2. **Goal & Action Tracking**: Breaks down long-term ambitions into actionable sub-goals and milestones.
3. **Cognitive Brain Architecture**: Dynamically synthesizes identity, active goals, and recent memories into an AI context prompt.
4. **Provider-Agnostic AI Engine**: Flexible LLM integration supporting Google Gemini, OpenAI, and Anthropic backends.

---

## 🏗️ Architecture & Technology Stack

```
                               ┌─────────────────────────┐
                               │   React 19 + Vite 8     │
                               │   Frontend Web App      │
                               └────────────┬────────────┘
                                            │ HTTP / REST
                                            ▼
                               ┌─────────────────────────┐
                               │  FastAPI Backend (Py)   │
                               └──────┬──────────────┬───┘
                                      │              │
                                      ▼              ▼
                       ┌────────────────────┐  ┌───────────────────┐
                       │  SQLAlchemy + DB   │  │   AIManager Layer │
                       │ (PostgreSQL/SQLite)│  │(Gemini/OpenAI/etc)│
                       └────────────────────┘  └───────────────────┘
```

### Frontend (`frontend/web`)
- **Framework**: React 19, TypeScript
- **Build Tool & Server**: Vite 8
- **Routing**: React Router v7 (`src/router/AppRouter.tsx`)
- **Styling**: Vanilla CSS with curated color schemes and modular stylesheets (`App.css`, `index.css`, `LandingPage.css`)
- **Pages**: Landing Page, Authentication / Login, User Dashboard, 404 Not Found

### Backend (`backend/app`)
- **Framework**: Python 3.11+, FastAPI
- **Database ORM**: SQLAlchemy 2.0 with Alembic migration support
- **Data Validation & Settings**: Pydantic v2 & `pydantic-settings`
- **Security & Auth**: PyJWT, Passlib (bcrypt password hashing)
- **Architecture**: Layered architecture (API Router → Service → Repository → Database Model)

### AI & Cognitive Brain Layer (`backend/app/brain` & `backend/app/ai`)
- **AIManager**: Unified multi-provider abstraction supporting **Google Gemini** (`gemini_provider.py`), **OpenAI**, and **Anthropic**.
- **Brain Engine (`BrainEngine`)**: Aggregates user profile, identity, goals, and memories via modular providers to construct context-rich brain snapshots.
- **Memory Analyzer**: Background AI process that automatically parses user interaction text to categorize and extract long-term memories.

---

## 📁 Repository Structure

```
poovi/
├── README.md                 # Main project documentation
├── LICENSE                   # Open-source license
├── backend/                  # FastAPI Python Application
│   ├── alembic.ini           # Alembic database migration config
│   ├── requirements.txt      # Python dependencies
│   ├── migrations/           # Database migration scripts
│   └── app/
│       ├── main.py           # FastAPI entrypoint and router registration
│       ├── ai/               # Multi-provider LLM manager & memory analyzer
│       ├── api/              # HTTP API Endpoints (auth, users, memory, goals, brain, database)
│       ├── brain/            # Cognitive Brain engine, prompt builders, providers
│       ├── chat/             # Interactive chat service and router
│       ├── core/             # App configuration, enums, logging
│       ├── database/         # SQLAlchemy session & connection management
│       ├── models/           # SQLAlchemy DB models (User, Goal, Memory, BrainSnapshot, etc.)
│       ├── repositories/     # Database access layer
│       ├── schemas/          # Pydantic request & response contracts
│       ├── security/         # Auth dependencies & JWT security utilities
│       └── services/         # Core business logic services
├── frontend/                 # Web Application
│   └── web/
│       ├── package.json      # Dependencies and npm scripts
│       ├── vite.config.ts    # Vite bundler configuration
│       └── src/
│           ├── main.tsx      # Application entrypoint
│           ├── components/   # UI components (common, layout, ui)
│           ├── pages/        # Route-level page views (LandingPage, Dashboard, LoginPage, NotFound)
│           └── router/       # React Router setup
├── docs/                     # Product & Engineering Documentation
│   ├── Architecture/         # Cognitive Brain & System Architecture specs (Poovi-Brain-v1.md)
│   ├── PRD/                  # Product Requirement Documents (poovi-v1.md)
│   ├── Database/             # ERD diagrams & database schemas (ERD-v1.md)
│   ├── API/                  # API specification & contracts (API-v1.md)
│   ├── Engineering/          # Coding standards & guidelines
│   ├── Product/              # Product roadmap and milestone notes
│   └── founder-journal.md    # Working journal for product decisions & goals
├── docker/                   # Container definitions (Docker / Docker Compose)
└── scripts/                  # Automation scripts
```

---

## ⚡ Quickstart & Local Setup

### Prerequisites

- **Python**: 3.11+
- **Node.js**: 18+
- **Database**: SQLite (default for development) or PostgreSQL

---

### 1. Setting Up the Backend

```bash
# Navigate to backend directory
cd backend

# Create a virtual environment
python -m venv .venv

# Activate virtual environment
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### Environment Configuration (`.env`)

Create a `.env` file inside the `backend/` folder:

```env
APP_NAME=Poovi
APP_VERSION=1.0.0
DATABASE_URL=sqlite:///./poovi.db

SECRET_KEY=your-super-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

PREFERRED_AI_PROVIDER=gemini
GEMINI_API_KEY=your-gemini-api-key
GEMINI_MODEL=gemini-1.5-flash
```

#### Run Database Migrations & Start Server

```bash
# Run Alembic migrations (if applicable)
alembic upgrade head

# Start FastAPI server with live reload
python -m uvicorn app.main:app --reload
```

The backend server will run at `http://localhost:8000`. Interactive API docs (Swagger UI) are accessible at `http://localhost:8000/docs`.

---

### 2. Setting Up the Frontend

```bash
# Navigate to frontend directory
cd frontend/web

# Install npm dependencies
npm install

# Start Vite development server
npm run dev
```

The web app will run locally at `http://localhost:5173`.

---

## 🔌 Key API Endpoints

| Category | Method | Endpoint | Description |
| :--- | :--- | :--- | :--- |
| **System** | `GET` | `/` | Root API welcome response |
| **Health** | `GET` | `/api/v1/health` | Health status endpoint |
| **Auth** | `POST` | `/api/v1/auth/register` | Register a new user |
| **Auth** | `POST` | `/api/v1/auth/login` | Authenticate user & get JWT token |
| **Brain** | `GET` | `/api/v1/brain` | Retrieve or build user's cognitive brain snapshot |
| **Goals** | `GET / POST` | `/api/v1/goals` | List or create user goals |
| **Memory** | `GET / POST` | `/memory` | Manage stored memories & context tags |
| **Chat** | `POST` | `/chat` | Send message to AI companion |

---

## 📚 Key Documentation Links

Detailed design specifications and architectural blueprints can be found under [`docs/`](docs/):

- 🧠 **Brain Architecture**: [`docs/Architecture/Poovi-Brain-v1.md`](docs/Architecture/Poovi-Brain-v1.md)
- 📋 **Product Requirements (PRD)**: [`docs/PRD/poovi-v1.md`](docs/PRD/poovi-v1.md)
- 🗄️ **Database Schema (ERD)**: [`docs/Database/ERD-v1.md`](docs/Database/ERD-v1.md)
- 🔌 **API Documentation**: [`docs/API/API-v1.md`](docs/API/API-v1.md)
- 💻 **Engineering Standards**: [`docs/Engineering/coding-standards.md`](docs/Engineering/coding-standards.md)
- 📔 **Founder Journal**: [`docs/founder-journal.md`](docs/founder-journal.md)

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).