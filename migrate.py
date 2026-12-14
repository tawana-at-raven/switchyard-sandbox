import sqlite3
import sys
from pathlib import Path

PENDING = 3


def pending(db):
    current = db.execute("PRAGMA user_version").fetchone()[0]
    files = sorted(Path(__file__).parent.glob("migrations/*.sql"))
    return [f for f in files if int(f.name.split("_")[0]) > current]


def main(db_path, check_only):
    with sqlite3.connect(db_path) as db:
        todo = pending(db)
        if check_only:
            return PENDING if todo else 0
        for f in todo:
            db.executescript(f.read_text())
            db.execute(f"PRAGMA user_version = {int(f.name.split('_')[0])}")
            print(f"applied {f.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], "--check" in sys.argv[2:]))
