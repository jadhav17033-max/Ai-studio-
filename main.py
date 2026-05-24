
from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="GoldenDrops AI Studio")

app.include_router(router)

@app.get("/")
def home():
    return {"message": "GoldenDrops AI Studio Running"}
