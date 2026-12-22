"""JSON for the cache, on the standard library only.

Replaces orjson, whose published versions carry an unpatched critical advisory.
"""

import json
from datetime import date, datetime
from enum import Enum
from typing import Any
from uuid import UUID


def _default(value: Any) -> Any:
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, UUID):
        return str(value)
    if isinstance(value, Enum):
        return value.value
    raise TypeError(f"{type(value).__name__} is not JSON serializable")


def dumps(value: Any) -> str:
    return json.dumps(
        value, default=_default, ensure_ascii=False, separators=(",", ":")
    )


def loads(value: str | bytes) -> Any:
    return json.loads(value)
