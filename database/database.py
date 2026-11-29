import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "macrostats.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def get_asset_id(cursor, asset_code):
    cursor.execute(
        """
        SELECT id
        FROM assets
        WHERE code = ?
        """,
        (asset_code,)
    )

    asset = cursor.fetchone()

    if asset is None:
        raise ValueError(f"Asset '{asset_code}' not found")

    return asset[0]


def save_market_volume(data):
    connection = get_connection()

    cursor = connection.cursor()

    asset_id = get_asset_id(
        cursor,
        data["instrument"]
    )

    cursor.execute(
        """
        INSERT INTO market_volume (
            source,
            asset_id,
            contract,
            expiration,
            price,
            volume,
            market_timestamp
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            data["source"],
            asset_id,
            data["contract"],
            data["expiration"],
            data["price"],
            data["volume"],
            data["market_timestamp"]
        )
    )

    connection.commit()
    connection.close()