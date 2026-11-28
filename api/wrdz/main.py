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
    max_results = 1_000

    count, results = db.search_pattern(pattern.pattern, max_results)
    max_results = len(results)

    if count <= max_results:
        wrd = "resultaat" if count == 1 else "resultaten"
        message = f"{count} {wrd} gevonden."
    else:
        message = f"{count} resultaten gevonden, de eerste {max_results} worden getoond."


    words = [Word(normalized=norm, originals=orig) for norm, orig in results]

    return SearchResponse(results=words, message=message)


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
        workers=settings.workers,
    )
