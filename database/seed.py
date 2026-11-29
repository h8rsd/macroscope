import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "macrostats.db"


assets = [
    ("EURUSD", "Euro / US Dollar", "forex"),
    ("XAUUSD", "Gold / US Dollar", "metal"),
]


def seed_assets():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.executemany(
        """
        INSERT OR IGNORE INTO assets (
            code,
            name,
            asset_type
        )
        VALUES (?, ?, ?)
        """,
        assets
    )

    connection.commit()
    connection.close()

    print("Assets seeded successfully.")


if __name__ == "__main__":
    seed_assets()