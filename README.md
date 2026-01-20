# AI Book Management System

## Tech Stack
- Python 3.10
- FastAPI
- Async SQLAlchemy
- PostgreSQL
- Llama3 (Ollama)
- Docker

## Features
- CRUD books
- AI-generated summaries
- Reviews & ratings
- JWT authentication
- Async APIs

## How to Run (Local)
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

Docker
docker compose up --build

API Docs

http://localhost:8000/docs
