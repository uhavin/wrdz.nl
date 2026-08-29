from typing import Annotated

import uvicorn
from fastapi import FastAPI, Query

from wrdz import db
from wrdz.config import settings
from wrdz.schemas import SearchPattern, SearchResponse, Word

app = FastAPI()

@app.get("/api/search", response_model=SearchResponse)
def search(
    pattern: Annotated[SearchPattern, Query()],
) -> SearchResponse:
    print(pattern)
    words = []
    res = db.search_pattern(pattern.pattern)
    for norm, orig in res.items():
        words.append(Word(normalized=norm,originals=orig))
    return SearchResponse(results=words)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


def serve():
    uvicorn.run(
        "wrdz.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.reload,
    )
