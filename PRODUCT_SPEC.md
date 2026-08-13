# Product Specification

## Purpose

`factory-m1-test-app` is the controlled test application for Milestone M1 of the autonomous AI Product Factory. It provides a small, deterministic full-stack target for future Builder, Challenger, and Repair agents.

## Functional requirements

- The backend exposes `GET /health`.
- A successful health response has HTTP status 200 and exactly this JSON body:

  ```json
  {"status":"healthy","service":"factory-m1-test-app"}
  ```

- The frontend renders a page titled `AI Factory M1 Test App`.

## Constraints

- Backend: Python, FastAPI, and pytest.
- Frontend: React, TypeScript, Vite, and Playwright.
- Local and CI execution must be reproducible.
- The application must not require credentials or external services.
- M1 intentionally excludes persistence, authentication, and product workflows.

