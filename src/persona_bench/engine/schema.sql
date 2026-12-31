CREATE TABLE IF NOT EXISTS models (
    id   TEXT NOT NULL PRIMARY KEY,
    name TEXT NOT NULL,
    size REAL NOT NULL CHECK (size > 0.0),
    type TEXT NOT NULL CHECK (type IN ('casual', 'multimodal', 'mistral3'))
) STRICT;

CREATE TABLE IF NOT EXISTS sessions (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    model_id TEXT NOT NULL REFERENCES models(id),
    created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime', 'subsec'))
);
