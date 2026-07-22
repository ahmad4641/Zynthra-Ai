# Zynthra-AI

Zynthra-AI is a comprehensive, AI-powered ecosystem containing a Web App, Mobile App, and a robust Backend API.

## 📦 Project Structure

- **`web/`**: Next.js 15 Web Application (React, TypeScript, Tailwind CSS, shadcn/ui, Framer Motion)
- **`mobile/`**: Flutter Mobile Application (Riverpod, Go Router)
- **`backend/`**: FastAPI Backend (Python, PostgreSQL, SQLAlchemy)
- **`packages/`**: Shared Design System and Configurations
  - `ui/`: Design tokens and shared UI resources
- **`docs/`**: Documentation (PRD, Architecture, API, Roadmap, etc.)

## 🚀 Roadmap & Development Order

1. ✅ **README.md**
2. ✅ **Folder Structure**
3. ⏳ **Design Tokens** (Colors, Typography, Spacing)
4. ⏳ **Landing Page**
5. ⏳ **Authentication**
6. ⏳ **Dashboard**
7. ⏳ **Chat**
8. ⏳ **AI Router**
9. ⏳ **PDF Chat**
10. ⏳ **AI Studio**

## 💻 Tech Stack

- **Frontend**: Next.js 15, TypeScript, Tailwind CSS, Framer Motion, shadcn/ui
- **Mobile**: Flutter, Riverpod, Go Router
- **Backend**: FastAPI, PostgreSQL, SQLAlchemy, Python 3
- **Design System**: Shared UI components and tokens

## 🛠 Setup & Run

### Web (Next.js)
```bash
cd web
npm install
npm run dev
```

### Mobile (Flutter)
```bash
cd mobile
flutter pub get
flutter run
```

### Backend (FastAPI)
```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
