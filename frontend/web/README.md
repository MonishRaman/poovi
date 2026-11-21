# Poovi Web Frontend

The modern React 19 web interface for **Poovi** — Personal AI Operating System. Built with React 19, TypeScript, and Vite.

---

## 🌟 Features & Views

The web dashboard is organized into 5 primary operating system views:

1. **💬 AI Assistant (`ChatView`)**:
   - Multi-conversation history with "+ New Chat" and conversation deletion.
   - Real-time token streaming via Server-Sent Events (SSE).
   - Dynamic tool action badges (e.g., `⚡ Retrieved knowledge: BCS303-module-3-pdf.pdf`).
   - Expandable source citation cards showing chunk index, cosine similarity score, and excerpt.

2. **📚 Knowledge Base (`KnowledgeView`)**:
   - Drag-and-drop file upload for PDF, Markdown, and TXT files.
   - Vector chunk stats, storage metrics, and real-time document indexing status (`READY` / `PROCESSING`).
   - Interactive Semantic Search tester to explore cosine similarity matches directly against 768-d embeddings.

3. **🎯 Goals & Planner (`GoalsView`)**:
   - Create, list, and track goals with categories, priority badges, and target dates.
   - **AI Strategic Plan Generation**: Trigger AI decomposition of goals into multi-phase milestones and actionable tasks.
   - Interactive task completion toggles (click on any task to mark completed/pending).

4. **🧠 Memory Engine (`MemoryView`)**:
   - Persistent memory management (preferences, facts, professional notes, learning goals).
   - Star importance ratings (1-5) and category badges.
   - Dynamic learning from chat interactions.

5. **⚡ Cognitive Brain (`BrainView`)**:
   - Live visualization of the user's cognitive snapshot.
   - Identity, technical level, current focus, learning style, communication preferences, and long-term ambitions.

---

## 🚀 Running the Frontend

```bash
cd frontend/web
npm install
npm run dev
```

The web client runs at `http://localhost:5173`.

Vite is pre-configured to proxy `/api` requests directly to `http://127.0.0.1:8000` during local development.

---

## 🏗️ Build & Validation

```bash
npm run build
```
Runs `tsc -b` and `vite build` to ensure zero type errors and generate optimized production assets in `dist/`.
