# CLAUDE.md - Development Instructions

## Project Style
* **Architecture**: Spec-Driven Development only.
* **Stack**: Python, UV package manager.
* **Pattern**: Clean code principles with proper modular structure.

## Run Commands
* **Run App**: `python3 src/main.py`
# Todo App - Phase II Master Instructions

## Project Overview
This is a Full-Stack Monorepo. 
- **Frontend**: Next.js (located in /frontend)
- **Backend**: FastAPI (located in /backend)
- **Database**: Neon PostgreSQL

## How to use Specs
All blueprints are in the `/specs` folder. 
1. Read the database schema first: @specs/database/schema.md
2. Read the API routes: @specs/api/rest-endpoints.md
3. Implement features one by one from @specs/features/

## Global Commands
- Run Frontend: `cd frontend && npm run dev`
- Run Backend: `cd backend && uvicorn main:app --reload`