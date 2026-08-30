from typing import Annotated

import uvicorn
from fastapi import FastAPI, Query, Request

from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from wrdz import db
from wrdz.config import settings
from wrdz.schemas import SearchPattern, SearchResponse, Word


limiter = Limiter(key_func=get_remote_address)

app = FastAPI()

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)


@app.get("/api/search", response_model=SearchResponse)
@limiter.limit("1/second")
def search(
    request: Request, pattern: Annotated[SearchPattern, Query()]
) -> SearchResponse:
    print(pattern)
    words = []
    res = db.search_pattern(pattern.pattern)
    for norm, orig in res.items():
        words.append(Word(normalized=norm, originals=orig))
    return SearchResponse(results=words)


@app.get("/api/health")
@limiter.limit("10/minute")
def health(request: Request) -> dict[str, str]:
    return {"status": "ok"}


def serve():
    uvicorn.run(
        "wrdz.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.reload,
    )
