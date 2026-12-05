# -*- coding: utf-8 -*-
import os
import sys

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ["DATABASE_URL"] = "sqlite:///./test_user_center.db"

from app.main import app  # noqa: E402

client = TestClient(app)


def test_register_success():
    r = client.post("/api/auth/register", json={"username": "tester", "password": "123456"})
    assert r.status_code in (201, 409)


def test_register_duplicate():
    client.post("/api/auth/register", json={"username": "dup", "password": "123456"})
    r = client.post("/api/auth/register", json={"username": "dup", "password": "123456"})
    assert r.status_code == 409


def test_register_short_password():
    r = client.post("/api/auth/register", json={"username": "shortpw", "password": "123"})
    assert r.status_code == 422


def test_login_success():
    client.post("/api/auth/register", json={"username": "loginuser", "password": "123456"})
    r = client.post("/api/auth/login", json={"username": "loginuser", "password": "123456"})
    assert r.status_code == 200
    assert "access_token" in r.json()


def test_login_wrong_password():
    client.post("/api/auth/register", json={"username": "wrongpw", "password": "123456"})
    r = client.post("/api/auth/login", json={"username": "wrongpw", "password": "654321"})
    assert r.status_code == 401


def test_me_without_token():
    r = client.get("/api/users/me")
    assert r.status_code == 401


def test_me_with_token():
    client.post("/api/auth/register", json={"username": "meuser", "password": "123456"})
    token = client.post("/api/auth/login", json={"username": "meuser", "password": "123456"}).json()["access_token"]
    r = client.get("/api/users/me", headers={"Authorization": "Bearer " + token})
    assert r.status_code == 200
    assert r.json()["username"] == "meuser"
