"""Convenience wiring for local usage."""

from __future__ import annotations

from .project_repository import ProjectRepository
from .readiness_service import ReadinessService
from .sample_data import SAMPLE_PROJECTS


def default_readiness_service() -> ReadinessService:
    """Build a readiness service backed by the bundled sample projects."""

    return ReadinessService(ProjectRepository(SAMPLE_PROJECTS))
