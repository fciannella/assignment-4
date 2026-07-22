"""Application service for deployment readiness reporting."""

from __future__ import annotations

from .models import DeploymentProject, ReadinessReport
from .project_repository import ProjectRepository


class ReadinessService:
    """Builds a readiness report from the latest project checklist."""

    def __init__(self, repository: ProjectRepository) -> None:
        self._repository = repository

    def assess(self, project_id: str) -> ReadinessReport | None:
        """Return a readiness report, or ``None`` for an unknown project."""

        project = self._repository.get(project_id)
        if project is None:
            return None

        completion_percentage = self._completion_percentage(project)
        ready = all(item.is_complete for item in project.items if item.required)
        summary = (
            f"{project.customer_name} deployment is "
            f"{'ready' if ready else 'not ready'} "
            f"({completion_percentage}% complete)."
        )
        return ReadinessReport(
            project_id=project.project_id,
            completion_percentage=completion_percentage,
            ready=ready,
            summary=summary,
        )

    @staticmethod
    def _completion_percentage(project: DeploymentProject) -> int:
        completed = sum(item.is_complete for item in project.items)
        return round(completed / len(project.items) * 100)
