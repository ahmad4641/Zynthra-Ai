# Zynthra AI - Comprehensive Architecture Report

**Generated on:** 17 July 2026
**Status:** Phase 16 Complete (Enterprise-Ready AI Platform)

---

## 1. Overview
Zynthra AI has evolved from a basic LLM chat interface into a highly intelligent, multi-agent AI operating system. The platform consists of a highly optimized Next.js frontend and a FastAPI backend powered by PostgreSQL, ChromaDB, and an advanced AI Routing system.

---

## 2. Core Architecture

### 2.1 Backend (FastAPI + Python)
The backend is structured into modular domains ensuring separation of concerns:
- **`app/main.py`**: The entry point with strict CORS policies and `slowapi` rate-limiting.
- **`app/routes/`**: API endpoints including authentication, projects, and the main `/chat/send` route.
- **`app/database/`**: SQLAlchemy integration mapping directly to a PostgreSQL database.
- **`app/ai_router/`**: The intelligent brain of Zynthra.
- **`app/agents/`**: Domain-specific workers (Code, Chat, Vision, Voice).
- **`app/memory/`**: Long-term semantic memory storage using ChromaDB.

### 2.2 Frontend (Next.js + React)
A modern, responsive, and beautifully animated UI:
- **Chat Window**: Supports markdown rendering, syntax highlighting, and "edit prompt" features.
- **Model Selector**: Allows users to manually force a model or leave it on "Auto".
- **Sidebar**: Searchable conversation history.

---

## 3. The Advanced AI Router
Instead of sending every request to a single model, Zynthra utilizes a multi-model architecture.

### Intent Classification
When a user sends a prompt, `intent_classifier.py` scans it for patterns to categorize the intent into:
- **`CODE`**: Programming tasks (e.g., "Create a flutter app").
- **`VISION`**: Image analysis tasks (e.g., "Describe this picture").
- **`VOICE`**: Audio tasks (e.g., "Transcribe this audio").
- **`MEMORY`**: Fact-stating tasks (e.g., "My company name is Zynthra").
- **`CHAT`**: Default general conversation.

### Agent Dispatch
Based on the intent, `router.py` dispatches the prompt to specialized agents:
- **`code_agent.py`**: Uses `claude-sonnet` (best for coding).
- **`vision_agent.py`**: Uses `gpt-4o` (multimodal capabilities).
- **`chat_agent.py`**: Uses `gpt-4o-mini` (fast and cost-effective).

*Note: All connections are routed through OpenRouter via `httpx` for maximum speed and access to dozens of state-of-the-art models without managing multiple API keys.*

---

## 4. Semantic Memory System
Zynthra AI boasts a "ChatGPT-like" long-term memory. 

### Dual-Write Architecture
When the user states a fact (e.g., "I love the color blue"):
1. **Extraction**: The `memory_engine.py` extracts the fact.
2. **Persistence**: Saved to PostgreSQL `users_memory` table for auditing and UI display.
3. **Semantic Embedding**: The fact is converted into mathematical vectors using `sentence-transformers` (all-MiniLM-L6-v2) and saved to **ChromaDB**.

### Context Injection (RAG)
When the user later asks, "What color should I paint my car?", the memory engine queries ChromaDB. ChromaDB returns the top 3 semantically closest vectors (e.g., "User loves the color blue"). This context is silently injected into the AI's prompt, allowing Zynthra to say: *"Since you love the color blue, you should paint your car blue!"*

---

## 5. Security & Deployment
- **Secrets Management**: Handled strictly via `.env` and validated through `pydantic-settings` in `config.py`.
- **Testing**: Fully tested backend (`pytest`) and frontend (`Jest`).
- **Containerization**: Production-ready `Dockerfile`s exist for both the frontend and backend, ready for deployment on Vercel and Render.
