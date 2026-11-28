import sqlite3

from wrdz import sql
from wrdz.config import settings
from wrdz.normalizers import normalize_nl


def create_db():
    db_path = settings.db_path
    backup = db_path.with_suffix(db_path.suffix + ".bak")

    had_existing = db_path.exists()
    if had_existing:
        print(f"Backing up {db_path}")
        db_path.replace(backup)
    try:
        print(f"(re-)creating database at {db_path}.")
        conn = sqlite3.connect(db_path)
        conn.execute(sql.CREATE_DB)
        conn.execute(sql.CREATE_INDEX)

        conn.commit()
    except Exception:
        print("Error while creating database.")
        if db_path.exists():
            db_path.unlink()
            print("Removed the database. Please retry the init.")
        if had_existing:
            backup.replace(db_path)
            print("Restored the previous database.")
        raise
    finally:
        conn.close()


def load_words():
    if not settings.download_path.exists():
        raise FileNotFoundError(settings.download_path.as_uri())

    with (
        open(settings.download_path, encoding="utf-8") as wordlist,
        sqlite3.connect(settings.db_path) as conn,
    ):
        words = []
        batch_size = 10_000
        total = 0
        grand_total = 0
        for line in wordlist:
            word = line.strip()
            if not word or word.startswith("#") or " " in word:
                continue

            normalized = normalize_nl(word)
            words.append((word, normalized, len(normalized)))

            if len(words) >= batch_size:
                conn.executemany(sql.INSERT_WORD, words)
                total += len(words)
                grand_total += total
                words = []
        if words:
            total += len(words)
            grand_total += total
            conn.executemany(sql.INSERT_WORD, words)
    conn.close()
    print(f"saved {grand_total} records to the database.")


def _deduplicate(results) -> dict[str, set[str]]:
    mapping: dict[str, set] = {}
    for original, normalized, _ in results:
        if normalized not in mapping:
            mapping[normalized] = set()
        mapping[normalized].add(original)
    return mapping


def search_pattern(pattern: str, limit: int = 1000) -> tuple[int, tuple[str, str]]:
    sql_search = pattern.replace(".", "_")
    conn = sqlite3.connect(settings.db_path)
    try:
        cursor = conn.cursor()

        result_count = cursor.execute(
            sql.COUNT_MATCHES,
            (sql_search, len(sql_search)),
        ).fetchone()[0]

        cursor.execute(
            sql.SEARCH_WORDS,
            (sql_search, len(sql_search), limit),
        )
        results = cursor.fetchall()
        return result_count, results
    finally:
        conn.close()
