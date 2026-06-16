# 파일명 : app / main.py

from fastapi import FastAPI
from app.routers.v1 import pill

app = FastAPI()
app.include_router(pill.router)
