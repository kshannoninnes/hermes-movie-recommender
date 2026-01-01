from fastapi import APIRouter, Query, HTTPException
from pydantic import BaseModel
import database.handler

router = APIRouter(prefix="/api/movies", tags=["Movies"])

class MovieHit(BaseModel):
    movie_id: int
    title: str
    similarity: float

TYPEAHEAD_SQL = """
SELECT movie_id, title, similarity
FROM public.search_movies_typeahead($1, $2, $3);
"""

@router.get("/typeahead", response_model=list[MovieHit])
async def typeahead(
    q: str = Query(..., min_length=2),          # avoid 1-char spam/noise
    limit: int = Query(10, ge=1, le=20),
    threshold: float = Query(0.20, ge=0.05, le=0.80),
):
    if database.handler.pool is None:
        raise HTTPException(status_code=500, detail="Database not connected")

    async with database.handler.pool.acquire() as conn:
        rows = await conn.fetch(TYPEAHEAD_SQL, q, limit, threshold)

    return [dict(r) for r in rows]
