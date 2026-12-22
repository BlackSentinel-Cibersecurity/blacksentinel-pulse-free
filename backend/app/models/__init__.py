"""Importing this package registers every table with SQLAlchemy."""

from app.models import (  # noqa: F401
    alert,
    api_endpoint,
    asset,
    certificate,
    cloud_resource,
    credential,
    dns_record,
    incident,
    integration,
    organization,
    policy,
    scan,
    threat,
    user,
    vulnerability,
)
