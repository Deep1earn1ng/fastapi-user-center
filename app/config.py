# -*- coding: utf-8 -*-
import os


class Settings:
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./user_center.db")
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-in-production")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))


settings = Settings()
