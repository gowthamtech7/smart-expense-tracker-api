# Smart Expense Tracker API

A REST API to manage personal expenses built with FastAPI and Python.

## Features
- Add an expense (title, amount, category, date)
- View all expenses
- Filter expenses by category
- Calculate total expenses (overall and by category)
- Delete an expense
- (Bonus) Automatically generated OpenAPI documentation

## Prerequisites
- Python 3.9+

## Installation

1. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

2. Install dependencies directly:
   ```bash
   pip install fastapi[all] uvicorn pytest httpx
   ```

## Running the Server

Start the FastAPI application using uvicorn:
```bash
uvicorn src.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

### OpenAPI Docs
FastAPI automatically generates interactive API documentation.
Visit `http://127.0.0.1:8000/docs` to see the Swagger UI and test the endpoints directly from your browser.

## Running Tests

Tests are written using `pytest`. To run the test suite:
```bash
pytest tests/
```
