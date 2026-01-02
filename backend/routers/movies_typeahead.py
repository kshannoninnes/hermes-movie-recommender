from datetime import datetime

from fastapi import APIRouter, Query, HTTPException
from pydantic import BaseModel

import db

router = APIRouter(prefix="/api/movies", tags=["Movies"])

class MovieHit(BaseModel):
    movie_id: int
    title: str
    release_date: datetime

TYPEAHEAD_SQL = """
SELECT movie_id, title, release_date
FROM hermes.search_movies_typeahead($1, $2);
"""

@router.get("/typeahead", response_model=list[MovieHit])
async def typeahead(
    q: str = Query(..., min_length=2),
    limit: int = Query(10, ge=1, le=20),
):
    if db.pool is None:
        raise HTTPException(status_code=500, detail="Database not connected")

    async with db.pool.acquire() as conn:
        rows = await conn.fetch(TYPEAHEAD_SQL, q, limit)

    return [dict(r) for r in rows]
