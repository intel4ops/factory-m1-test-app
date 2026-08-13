# Agent Operating Guide

This repository is the controlled Milestone M1 application for the autonomous AI Product Factory.

## Working rules

- Read `PRODUCT_SPEC.md`, `DEFINITION_OF_DONE.md`, and `TEST_PLAN.md` before changing behavior.
- Keep backend and frontend concerns separated.
- Put backend application logic in services, not route handlers.
- Add or update automated tests for every behavior change.
- Preserve the exact `/health` response contract.
- Run the checks documented in `TEST_PLAN.md` before reporting completion.
- Store factory work inputs in `.factory/tasks` and execution evidence in `.factory/reports`.
- Never commit secrets, generated dependencies, test artifacts, or local environment files.
- Use a feature branch and a focused pull request; never commit directly to `main`.

