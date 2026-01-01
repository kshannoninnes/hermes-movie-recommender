from fastapi import APIRouter, Query, HTTPException
import database.handler
from pydantic import BaseModel

class Recommendation(BaseModel):
    movie_id: int
    title: str
    genres: str
    semantic_sim: float
    final_score: float


router = APIRouter(prefix="/api/recommendations", tags=["Recommendations"])

RECOMMEND_SQL = """
SELECT movie_id, title, genres, semantic_sim, final_score
FROM public.get_movie_recommendations($1)
ORDER BY final_score DESC;
"""

@router.get("", response_model=list[Recommendation])
async def recommend(movie_id: int = Query(..., ge=1)):
    async with database.handler.pool.acquire() as conn:
        rows = await conn.fetch(RECOMMEND_SQL, movie_id)

    return [dict(r) for r in rows]
