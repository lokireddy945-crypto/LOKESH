# HealthNova AI — Comprehensive Full-Stack Project
This repository contains the frontend, backend, database schema, authentication integration, patient/doctor/admin workspace routes, assessment and camera components, API modules, AI adapters, Docker, CI and setup documentation for the HealthNova AI platform.

## Run
1. Extract this ZIP.
2. Copy `.env.example` to `.env` and configure Supabase/PostgreSQL.
3. Run `docker compose up --build`.
4. Open http://localhost:5173 and API docs at http://localhost:8000/docs.

Without Docker: install Python 3.12+ and Node 20+. In `backend`: `pip install -r requirements.txt && uvicorn app.main:app --reload`. In `frontend`: `npm install && npm run dev`.

## Important
This is a broad, working-code scaffold, not a finished clinically validated healthcare product. Configure Supabase, email, database, private Storage, role policies and production JWT/JWKS verification. AI adapters return `not_configured` until real validated models are integrated. Do not use real patient data until security, privacy, clinical and legal reviews are complete. See `docs/FEATURE-MATRIX.md`.
