# Zynthra AI Developer Guide

## Architecture

Zynthra AI follows a modern, scalable full-stack architecture:
- **Frontend**: Next.js 15 (React), styled with TailwindCSS. Heavy use of Server Components and client-side hooks.
- **Backend**: FastAPI (Python) for asynchronous, high-performance API routes.
- **Database**: PostgreSQL (managed via SQLAlchemy & Alembic).
- **AI Router**: An intelligent routing layer that dispatches prompts to multiple LLMs via OpenRouter, with built-in fallbacks.

## Setup Instructions

### Backend
1. `cd backend`
2. `python -m venv venv`
3. `source venv/bin/activate` (or `venv\Scripts\activate` on Windows)
4. `pip install -r requirements.txt`
5. Create a `.env` file and populate it with `DATABASE_URL`, `OPENROUTER_API_KEY`, etc.
6. `uvicorn app.main:app --reload`

### Frontend
1. `cd web`
2. `npm install`
3. `npm run dev`

## Deployment

The project is fully dockerized.
Use `docker-compose up --build -d` for a production-like local environment.
For production, deploy the `web` Docker image to Vercel/Render and `backend` to Render/Railway. Ensure you set all environment variables securely.
