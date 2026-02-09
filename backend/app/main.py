from typing import Dict

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.configuration import settings
from app.routes import router as network_router


app: FastAPI = FastAPI(title="Guiki backend", version="1.0.0")


app.add_middleware(
    middleware_class=CORSMiddleware,
    allow_credentials=True,
    allow_origins=[settings.FRONTEND_URL],
    allow_methods=["GET", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(network_router)


@app.get("/")
async def read_root() -> Dict[str, str]:
    return {"message": "Welcome to the IP Address Information API."}
