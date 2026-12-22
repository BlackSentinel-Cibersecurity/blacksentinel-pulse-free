"""The Docker image installs requirements.txt: the app must import and serve."""

import os
import subprocess
import sys

from app.main import app


def test_app_imports_and_builds_its_schema():
    paths = app.openapi()["paths"]
    assert "/api/v1/health" in paths


def test_every_table_is_created_on_an_empty_database(tmp_path):
    """Runs in its own process, so nothing else has imported the models."""
    code = (
        "import asyncio\n"
        "from app.core.database import Base, engine, init_db\n"
        "asyncio.run(init_db())\n"
        "assert 'threat_intelligence' in Base.metadata.tables\n"
    )
    env = {**os.environ, "DATABASE_URL": f"sqlite+aiosqlite:///{tmp_path}/new.db"}
    done = subprocess.run(
        [sys.executable, "-c", code], env=env, capture_output=True, text=True
    )
    assert done.returncode == 0, done.stderr
