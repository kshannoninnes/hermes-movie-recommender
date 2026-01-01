import logging
import sys
from contextlib import asynccontextmanager

from fastapi import FastAPI

from routers import recommend, movies

import backend.database.handler as db

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(_app: FastAPI):
    await db.connect_db()
    yield
    await db.close_db()

app = FastAPI(title="Hermes Movie API", lifespan=lifespan)

app.include_router(recommend.router)
app.include_router(movies.router)

@app.get("/")
async def root():
    return {"message": "API is running"}
