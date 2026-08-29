import httpx
from wrdz.config import settings


def download_wordlist() -> None:
    source = str(settings.wordlist_url)
    dest = settings.download_path
    response = httpx.get(source, timeout=10)
    response.raise_for_status()
    dest.write_text(response.text, encoding="utf-8")
