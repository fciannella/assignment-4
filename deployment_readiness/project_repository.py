"""Access to deployment project records."""

from __future__ import annotations

from collections.abc import Sequence

from .models import DeploymentProject


class ProjectRepository:
    """An in-memory project repository used by the service."""

    def __init__(self, projects: Sequence[DeploymentProject]) -> None:
        self._projects = {project.project_id: project for project in projects}

    def get(self, project_id: str) -> DeploymentProject | None:
        """Return a project by id, or ``None`` when it is unknown."""

        return self._projects.get(project_id)
