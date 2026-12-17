SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS analyses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_type TEXT NOT NULL CHECK(source_type IN ('url', 'text', 'file')),
    source_url TEXT,
    status TEXT NOT NULL CHECK(status IN ('pending', 'completed', 'failed'))
        DEFAULT 'pending',
    disclaimer TEXT NOT NULL,
    error TEXT,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS clauses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    analysis_id INTEGER NOT NULL,
    quote TEXT NOT NULL,
    risk_level TEXT NOT NULL CHECK(risk_level IN ('Low', 'Medium', 'High')),
    category TEXT NOT NULL,
    explanation TEXT NOT NULL,
    chunk_index INTEGER,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (analysis_id) REFERENCES analyses(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_clauses_analysis_id
    ON clauses(analysis_id);

CREATE INDEX IF NOT EXISTS idx_clauses_risk_level
    ON clauses(risk_level);
"""