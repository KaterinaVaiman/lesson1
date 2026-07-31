"""Shared fixtures for the YouGile API tests."""

from __future__ import annotations

import os
from collections.abc import Iterator
from uuid import uuid4

import pytest

from yougile_api import YouGileProjectsApi


def unique_project_title(prefix: str = "SkyPro API test") -> str:
    """Return a title that cannot clash with another test run."""
    return f"{prefix} {uuid4().hex[:12]}"


@pytest.fixture(scope="session")
def api_client() -> Iterator[YouGileProjectsApi]:
    """Create one authenticated client without exposing its key in code."""
    api_key = os.getenv("YOUGILE_API_KEY", "").strip()
    if not api_key:
        pytest.skip(
            "Set YOUGILE_API_KEY before running the integration tests."
        )

    base_url = os.getenv(
        "YOUGILE_BASE_URL",
        "https://yougile.com/api-v2",
    )
    client = YouGileProjectsApi(api_key=api_key, base_url=base_url)
    yield client
    client.close()


@pytest.fixture
def project_id(api_client: YouGileProjectsApi) -> Iterator[str]:
    """Create a project for a test and archive it after the test."""
    response = api_client.create_project(unique_project_title())
    assert response.status_code == 201, response.text
    created_id = response.json()["id"]

    yield created_id

    cleanup_response = api_client.archive_project(created_id)
    assert cleanup_response.status_code == 200, cleanup_response.text
