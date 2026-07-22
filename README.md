# Deployment readiness service

## Scenario

This repository contains a small service used by a fictional implementation
team to report whether a customer's deployment checklist is complete. It loads
a project, calculates checklist progress, and tells the team whether the
deployment is ready.

The customer now needs the report to distinguish ordinary unfinished work from
work that is blocked by an external dependency.

This is intentionally a warm-up-sized forward deployed engineer exercise. The
requested behavior is concentrated in the response model and the readiness
service; it does not require a new framework, algorithm, or data store.

## Candidate task

1. Read [`CUSTOMER_BRIEF.md`](CUSTOMER_BRIEF.md).
2. Explore the package and find the public entry point.
3. Run the tests to see current behavior and the unmet requirements.
4. Implement the customer request while preserving existing fields.
5. Keep the change small and readable.

At the starter state, `10` tests pass and `7` customer-requirement tests fail.
Those failures are intentional. They should all be resolved by the same small
feature, not by seven unrelated fixes.

If you want to practice working with the interview's Lite agent, an optional
starter prompt is available in [`LITE_AGENT_PROMPT.md`](LITE_AGENT_PROMPT.md).

## Setup

Python 3.11 or newer is required.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
pytest -q
```

On Windows, activate the environment with `.venv\Scripts\activate`.

## Constraints

- No network, API, database, or domain knowledge is required.
- `ReadinessService.assess` must remain the public entry point.
- Preserve the existing `completion_percentage`, `ready`, and `summary` fields.
- A small helper method is welcome, but avoid replacing the application.

## Suggested 60-minute pacing

- 10 minutes: read the brief, models, service, and tests.
- 30 minutes: implement the response fields and decision rules.
- 10 minutes: run tests and fix edge cases.
- 10 minutes: explain the design and discuss what you would add in production.

## Completion criteria

The exercise is complete when all tests pass and the readiness report clearly
distinguishes `READY`, `IN_PROGRESS`, and `BLOCKED` projects.
