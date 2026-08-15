# factory-m1-test-app

Controlled full-stack test application for Milestone M1 of the autonomous AI Product Factory.

## Prerequisites

- Python 3.12+
- Node.js 20+
- npm 10+
- Docker (optional)

## Backend

```bash
cd backend
python -m venv .venv
# PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Open `http://localhost:8000/health`.

The backend also exposes `GET http://localhost:8000/version`, which returns:

```json
{
  "service": "factory-m1-test-app",
  "version": "0.1.0",
  "environment": "test"
}
```

Run backend checks:

```bash
python -m ruff format --check .
python -m ruff check .
python -m mypy app tests
python -m pytest
```

## Frontend

```bash
cd frontend
npm ci
npm run dev
```

Open `http://localhost:5173`.

Run frontend checks:

```bash
npm run format:check
npm run lint
npm run typecheck
npm run build
npx playwright install chromium
npm test
```

## Docker

```bash
docker compose up --build
```

The frontend is available at `http://localhost:8080`; the backend is available at `http://localhost:8000`.

## Factory control files

Factory task definitions belong in `.factory/tasks`. Execution results and handoff evidence belong in `.factory/reports`.
