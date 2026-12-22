from datetime import datetime
from uuid import UUID

import pytest

from app.core import jsonutil


def test_round_trip_and_types():
    uid = UUID("12345678-1234-5678-1234-567812345678")
    text = jsonutil.dumps(
        {
            "at": datetime(2026, 1, 2, 3, 4, 5),
            "id": uid,
            "name": "ñ",
            "n": [1, None, True],
        }
    )
    assert isinstance(text, str)
    assert jsonutil.loads(text) == {
        "at": "2026-01-02T03:04:05",
        "id": str(uid),
        "name": "ñ",
        "n": [1, None, True],
    }
    assert jsonutil.loads(text.encode()) == jsonutil.loads(text)


def test_unknown_objects_are_rejected():
    with pytest.raises(TypeError):
        jsonutil.dumps({"x": object()})
