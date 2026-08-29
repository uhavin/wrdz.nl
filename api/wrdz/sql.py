CREATE_DB = """
CREATE TABLE IF NOT EXISTS words (
    id INTEGER PRIMARY KEY,
    original TEXT NOT NULL,
    normalized TEXT NOT NULL,
    length INTEGER NOT NULL
)
"""

CREATE_INDEX = "CREATE INDEX IF NOT EXISTS idx_words ON words(length, normalized)"
INSERT_WORD = "INSERT INTO words (original, normalized, length) VALUES (?, ?, ?)"

SEARCH_WORDS = """
SELECT original, normalized, length 
FROM words 
WHERE normalized like ? AND length = ?
"""
