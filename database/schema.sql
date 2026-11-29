CREATE TABLE IF NOT EXISTS assets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    asset_type TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS market_volume (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source TEXT NOT NULL,
    asset_id INTEGER NOT NULL,
    contract TEXT NOT NULL,
    expiration TEXT NOT NULL,
    price REAL NOT NULL,
    volume INTEGER NOT NULL,
    market_timestamp TEXT NOT NULL,

    FOREIGN KEY (asset_id) REFERENCES assets(id)
);

CREATE TABLE IF NOT EXISTS daily_volume (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    asset_id INTEGER NOT NULL,
    volume_date DATE NOT NULL,
    total_volume INTEGER NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (asset_id) REFERENCES assets(id),
    UNIQUE(asset_id, volume_date)
);
