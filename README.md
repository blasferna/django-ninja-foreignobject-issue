# Django Ninja ForeignObject Issue Reproduction

This repository reproduces a Django Ninja issue when using `ForeignObject` fields.

## Running the Project

### Prerequisites

- uv (for dependency management)

### Setup and Run

1. Clone this repository
2. Install dependencies:
   ```bash
   uv sync
   ```
3. Run the Django development server:
   ```bash
   uv run manage.py runserver
   ```

The error will occur immediately when Django tries to start the server.

**Note:** The `db.sqlite3` file is included in the repository for easy reproduction. 