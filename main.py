import uvicorn
from fastapi import FastAPI
from src.db import init_db
from src.chat.routes import router as chat_router

app = FastAPI(title="Simple Dating Chat")

app.include_router(chat_router)


@app.on_event("startup")
async def startup_event():
    await init_db()


@app.get("/healthz")
def healthz():
    return {"ok": True}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
