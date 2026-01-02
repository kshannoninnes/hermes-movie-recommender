from fastapi import APIRouter, Query
from pydantic import BaseModel

from services.recommender import recommend_movies


class Recommendation(BaseModel):
    movie_id: int
    title: str
    genres: str
    poster_path: str
    semantic_sim: float
    final_score: float


router = APIRouter(prefix="/api/recommendations", tags=["Recommendations"])


@router.get("", response_model=list[Recommendation])
async def recommend(movie_id: int = Query(..., ge=1)):
    ranked = await recommend_movies(movie_id)

    return [
        Recommendation(
            movie_id=candidate.movie_id,
            title=candidate.title,
            genres=candidate.genres,
            poster_path=candidate.poster_path,
            semantic_sim=candidate.semantic_sim,
            final_score=final_score,
        )
        for candidate, final_score in ranked
    ]
