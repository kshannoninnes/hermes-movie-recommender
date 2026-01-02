from db import fetch_candidate_features, fetch_seed_profile
from services.ranker import rank_candidates


async def recommend_movies(seed_movie_id: int):
    seed = await fetch_seed_profile(seed_movie_id)
    candidates = await fetch_candidate_features(seed_movie_id)
    return rank_candidates(seed, candidates, top_k=5)

