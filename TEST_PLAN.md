# Test Plan

## Backend

From `backend`:

```bash
python -m ruff format --check .
python -m ruff check .
python -m mypy app tests
python -m pytest
```

The health test asserts status 200 and exact JSON equality.

## Frontend

From `frontend`:

```bash
npm run format:check
npm run lint
npm run typecheck
npm run build
npx playwright install chromium
npm test
```

The Playwright smoke test starts the Vite preview server and verifies the required heading.

## Docker

From the repository root:

```bash
docker compose config
docker compose build
```

