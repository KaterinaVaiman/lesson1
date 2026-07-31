"""Client for the YouGile projects API used by lesson 8 tests."""

from __future__ import annotations

from typing import Any

import requests


class YouGileProjectsApi:
    """Small service object for project-related API calls."""

    def __init__(
        self,
        api_key: str,
        base_url: str = "https://yougile.com/api-v2",
        timeout: float = 20.0,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/json",
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            }
        )

    def create_project(
        self,
        title: str | None = None,
        **extra_fields: Any,
    ) -> requests.Response:
        """Create a project; omit title to exercise validation errors."""
        payload: dict[str, Any] = dict(extra_fields)
        if title is not None:
            payload["title"] = title
        return self.session.post(
            f"{self.base_url}/projects",
            json=payload,
            timeout=self.timeout,
        )

    def update_project(
        self,
        project_id: str,
        **fields: Any,
    ) -> requests.Response:
        """Update a project by ID."""
        return self.session.put(
            f"{self.base_url}/projects/{project_id}",
            json=fields,
            timeout=self.timeout,
        )

    def get_project(self, project_id: str) -> requests.Response:
        """Return a project by ID."""
        return self.session.get(
            f"{self.base_url}/projects/{project_id}",
            timeout=self.timeout,
        )

    def archive_project(self, project_id: str) -> requests.Response:
        """Mark a project as deleted using the API-supported flag."""
        return self.update_project(project_id, deleted=True)

    def close(self) -> None:
        """Close the underlying HTTP session."""
        self.session.close()
