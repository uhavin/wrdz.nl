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

COUNT_MATCHES = """
SELECT count(DISTINCT normalized) FROM words 
WHERE normalized LIKE ? AND length = ?;
"""

SEARCH_WORDS = """
SELECT normalized, GROUP_CONCAT(original, ', ' ORDER BY original) as originals
FROM words
WHERE normalized LIKE ? AND length = ?
GROUP BY normalized
ORDER BY normalized
LIMIT ?
"""
