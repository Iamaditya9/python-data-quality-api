# Python Data Quality API

> A focused FastAPI service for validating structured records.

[![Language](https://img.shields.io/badge/Language-Python%203.12-informational)](#)
[![Focus](https://img.shields.io/badge/Focus-FastAPI-informational)](#)
[![Testing](https://img.shields.io/badge/Testing-Included-success)](#)
[![License](https://img.shields.io/badge/License-MIT-blue)](LICENSE)

## ⚡ What this demonstrates

- Pydantic request validation
- Business-level quality checks
- FastAPI OpenAPI documentation
- Pytest-compatible integration tests
- Docker runtime

<details>
<summary><b>Architecture</b></summary>

```text
Client / CLI
    |
    v
Application layer
    |
    +--> Validation
    +--> Business rules
    +--> Persistence / adapter
    |
    v
Tests + structured error handling
```

</details>

<details>
<summary><b>API surface</b></summary>

| Route | Purpose |
|---|---|
| `GET /health` | Service health |
| `POST /validate` | Validate a record |

</details>

## 🚀 Quick start

```text
python -m venv .venv
pip install -r requirements.txt
uvicorn app:app --reload

GET /health
POST /validate
```

<details>
<summary><b>Repository structure</b></summary>

```text
app.py
requirements.txt
Dockerfile
tests/test_app.py
```

</details>

<details>
<summary><b>Recruiter scan</b></summary>

**Skills demonstrated:** Python 3.12, FastAPI, Automated Testing

**Engineering signals:** API design, validation, testing, modular design, error handling, documentation, version control.

</details>

## 👤 Author

**Aditya Yadav** — Software Development / Full-Stack Engineering

- LinkedIn: https://www.linkedin.com/in/aditya-yadav-tech
- Email: ydaditya39@gmail.com

---

Start with the architecture, tests, and API contract. The project is intentionally compact so the engineering decisions are easy to inspect.
