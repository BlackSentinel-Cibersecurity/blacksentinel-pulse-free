"""Session tokens: what is accepted and, above all, what is not."""

import base64
import json
from datetime import timedelta

import jwt
import pytest

from app.core import security
from app.core.config import settings

KEY = "k" * 64


@pytest.fixture(autouse=True)
def _key(monkeypatch):
    monkeypatch.setattr(settings, "SECRET_KEY", KEY)


def _part(value: dict) -> str:
    return base64.urlsafe_b64encode(json.dumps(value).encode()).rstrip(b"=").decode()


def test_round_trip():
    access = security.decode_token(security.create_access_token(7))
    refresh = security.decode_token(security.create_refresh_token(7))
    assert (access["sub"], access["type"]) == ("7", "access")
    assert (refresh["sub"], refresh["type"]) == ("7", "refresh")


def test_expired_token_is_rejected():
    token = security.create_access_token(7, timedelta(seconds=-5))
    assert security.decode_token(token) is None


def test_other_key_and_altered_token_are_rejected():
    other = jwt.encode({"sub": "7"}, "x" * 64, algorithm="HS256")
    head, _, signature = security.create_access_token(7).split(".")
    altered = f"{head}.{_part({'sub': '1', 'type': 'access'})}.{signature}"
    assert security.decode_token(other) is None
    assert security.decode_token(altered) is None


def test_unsigned_and_other_algorithms_are_rejected():
    unsigned = f"{_part({'alg': 'none', 'typ': 'JWT'})}.{_part({'sub': '7'})}."
    stronger = jwt.encode({"sub": "7"}, KEY, algorithm="HS512")
    assert security.decode_token(unsigned) is None
    assert security.decode_token(stronger) is None


@pytest.mark.parametrize("value", ["", "abc", "a.b.c", None, 7])
def test_garbage_is_rejected(value):
    assert security.decode_token(value) is None
