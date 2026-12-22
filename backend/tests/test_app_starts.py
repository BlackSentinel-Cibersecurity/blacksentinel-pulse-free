"""The Docker image installs requirements.txt: the app must import and serve."""

from app.main import app


def test_app_imports_and_builds_its_schema():
    paths = app.openapi()["paths"]
    assert "/api/v1/health" in paths
