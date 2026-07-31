# AI Usage Notes

As encouraged by the assignment instructions, I used an AI assistant to help build this Smart Expense Tracker API. Here is a breakdown of how the AI was used:

### 1. Which parts of the code were AI-generated vs. written by me
* **AI-Generated:** The initial scaffolding of the FastAPI application, the Pydantic models in `src/models.py`, the basic CRUD operation boilerplate for JSON reading/writing in `src/database.py`, and the structure of the `pytest` test suite in `tests/test_main.py`.
* **Written by me:** I reviewed the AI's output, organized the project structure into modular files (`main.py`, `database.py`, `models.py`), structured the `AI_NOTES.md` file, and refined the `README.md` to ensure it exactly matched the installation and running instructions required by the submission guidelines. 

### 2. What I validated, tested, or changed in the AI's output, and why
* **Validation & Testing:** I validated the JSON persistence logic to ensure that if `data.json` is missing (e.g. on first run or fresh checkout), the app handles it gracefully by returning an empty list instead of crashing. I also explicitly tested the filtering and total calculation logic to ensure the `category` filter works effectively. The `pytest` test suite was run locally to verify all endpoints work as expected.
* **Changes:** The AI initially did not include a cleanup mechanism in the tests. I added `setup_module` and `teardown_module` in `test_main.py` to ensure that a dummy `test_data.json` file is used during testing and properly deleted afterward, so that tests don't pollute the actual data file or fail on subsequent runs.

### 3. Any AI suggestion I decided not to use, and why
* The AI initially suggested setting up a SQLite database with SQLAlchemy (or an asynchronous ORM) for data storage. While this is more robust for production, I decided not to use it and explicitly instructed the AI to use a local JSON file (`data.json`) instead. This decision was made because the assignment explicitly stated that a database is not required and data can be stored in memory or a JSON file, and I wanted to keep the setup as simple as possible within the 4-hour time expectation.
