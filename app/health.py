import json
import sqlite3
import sys
from pathlib import Path

from app.schema import REQUIRED_SCHEMA


def check(db_path):
    if not json.loads((Path(__file__).parent / "health.json").read_text())["healthy"]:
        return "health.json reports unhealthy"
    with sqlite3.connect(db_path) as db:
        schema = db.execute("PRAGMA user_version").fetchone()[0]
    if schema < REQUIRED_SCHEMA:
        return f"schema {schema} is older than required {REQUIRED_SCHEMA}"
    return None


if __name__ == "__main__":
    problem = check(sys.argv[1])
    print(problem or "healthy")
    sys.exit(1 if problem else 0)
