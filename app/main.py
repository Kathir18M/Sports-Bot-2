from fastapi import FastAPI
from app.routes.chatbot import router

app = FastAPI(
    title="SportsBot API",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def home():

    return {
        "message": "Vanakkam Da Mapla Nan Dhan Sports Bot Backend Server "
    }


@app.get("/health")
def health():

    return {
        "status": "OK"
    }