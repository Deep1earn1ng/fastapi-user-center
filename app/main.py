# -*- coding: utf-8 -*-
from fastapi import FastAPI

from .database import Base, engine
from .routers.users import router as users_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Center", description="注册 / 登录 / JWT 鉴权 / 角色权限")
app.include_router(users_router)


@app.get("/health")
def health():
    return {"status": "ok"}
