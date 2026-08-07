import sys
import pathlib

# Add project root to sys.path so app.* imports work when running from parent directory
project_dir = pathlib.Path(__file__).parent.parent.resolve()
if str(project_dir) not in sys.path:
    sys.path.insert(0, str(project_dir))

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.routes.chatbot import router
from app.rag.startup import rag_pipeline


@asynccontextmanager
async def lifespan(app: FastAPI):

    print("=" * 60)
    print("Starting SportsBot...")
    print("=" * 60)

    rag_pipeline.initialize()

    yield

    print("=" * 60)
    print("Stopping SportsBot...")
    print("=" * 60)


app = FastAPI(
    title="SportsBot API",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(router)


@app.get("/")
def home():

    return {
        "message": "Vanakkam Da Mapla Nan Dhan Sports Bot Backend Server"
    }


@app.get("/health")
def health():

    return {
        "status": "OK"
    }