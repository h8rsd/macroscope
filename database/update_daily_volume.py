from database import get_connection

with get_connection() as conn:
    with open("sql/update_daily_volume.sql", encoding="utf-8") as f:
        conn.executescript(f.read())

    conn.commit()
