"""Positive and negative tests for all required project methods."""

from __future__ import annotations

from uuid import uuid4

from requests import Response

from conftest import unique_project_title
from yougile_api import YouGileProjectsApi


def assert_api_error(response: Response, expected_status: int) -> None:
    """Check both the negative status code and documented error details."""
    assert response.status_code == expected_status, response.text
    body = response.json()
    error_text = body.get("error") or body.get("message")
    assert error_text, f"Error details are absent: {body}"


def test_create_project_positive(api_client: YouGileProjectsApi) -> None:
    """POST creates a project and returns its ID."""
    title = unique_project_title("SkyPro POST positive")
    response = api_client.create_project(title)

    assert response.status_code == 201, response.text
    project_id = response.json()["id"]
    assert isinstance(project_id, str) and project_id

    try:
        get_response = api_client.get_project(project_id)
        assert get_response.status_code == 200, get_response.text
        assert get_response.json()["title"] == title
    finally:
        cleanup_response = api_client.archive_project(project_id)
        assert cleanup_response.status_code == 200, cleanup_response.text


def test_create_project_without_title_negative(
    api_client: YouGileProjectsApi,
) -> None:
    """POST rejects a body without the required title field."""
    response = api_client.create_project()

    assert_api_error(response, expected_status=400)


def test_update_project_positive(
    api_client: YouGileProjectsApi,
    project_id: str,
) -> None:
    """PUT changes a project's title and returns its ID."""
    new_title = unique_project_title("SkyPro PUT positive")
    response = api_client.update_project(project_id, title=new_title)

    assert response.status_code == 200, response.text
    assert response.json()["id"] == project_id

    get_response = api_client.get_project(project_id)
    assert get_response.status_code == 200, get_response.text
    assert get_response.json()["title"] == new_title


def test_update_missing_project_negative(
    api_client: YouGileProjectsApi,
) -> None:
    """PUT returns 404 for a syntactically valid but unknown ID."""
    missing_id = str(uuid4())
    response = api_client.update_project(
        missing_id,
        title=unique_project_title("SkyPro PUT negative"),
    )

    assert_api_error(response, expected_status=404)


def test_get_project_positive(
    api_client: YouGileProjectsApi,
    project_id: str,
) -> None:
    """GET returns all key fields of an existing project."""
    response = api_client.get_project(project_id)

    assert response.status_code == 200, response.text
    project = response.json()
    assert project["id"] == project_id
    assert isinstance(project["title"], str) and project["title"]
    assert isinstance(project["timestamp"], (int, float))
    assert project.get("deleted", False) is False


def test_get_missing_project_negative(
    api_client: YouGileProjectsApi,
) -> None:
    """GET returns 404 and an error message for an unknown ID."""
    response = api_client.get_project(str(uuid4()))

    assert_api_error(response, expected_status=404)
