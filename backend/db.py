import os
import asyncpg
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("PGHOST")
DB_PORT = int(os.getenv("PGPORT", "5432"))
DB_NAME = os.getenv("PGDATABASE")
DB_USER = os.getenv("PGUSER")
DB_PASSWORD = os.getenv("PGPASSWORD")
CANDIDATE_POOL = 8000

pool: asyncpg.Pool | None = None


@dataclass(frozen=True)
class SeedProfile:
    movie_id: int
    is_family: bool
    is_comedy: bool
    is_documentary: bool
    is_animation: bool
    genre_count: int


@dataclass(frozen=True)
class CandidateFeatures:
    movie_id: int
    title: str
    genres: str
    poster_path: str
    semantic_sim: float

    is_family: bool
    is_comedy: bool
    is_documentary: bool
    is_animation: bool

    genre_overlap_ratio: float
    overlap_count: int
    genre_count: int

    extra_prevalence_sum: float


async def connect():
    global pool
    if pool is None:
        pool = await asyncpg.create_pool(
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            min_size=1,
            max_size=10,
        )


async def close():
    global pool
    if pool:
        await pool.close()
        pool = None


async def fetch_seed_profile(movie_id: int) -> SeedProfile:
    assert pool is not None, "Database pool not initialized"
    row = await pool.fetchrow(
        "SELECT * FROM hermes.get_seed_profile($1)",
        movie_id,
    )
    return SeedProfile(**row)


async def fetch_candidate_features(movie_id: int):
    assert pool is not None, "Database pool not initialized"
    rows = await pool.fetch(
        "SELECT * FROM hermes.get_candidate_features($1, $2)",
        movie_id,
        CANDIDATE_POOL,
    )
    return [CandidateFeatures(**dict(r)) for r in rows]
