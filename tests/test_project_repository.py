from __future__ import annotations

from deployment_readiness.project_repository import ProjectRepository


def test_get_returns_matching_project(make_project):
    project = make_project(project_id="project-42")
    repository = ProjectRepository([project])

    assert repository.get("project-42") is project


def test_get_returns_none_for_unknown_project(make_project):
    repository = ProjectRepository([make_project()])

    assert repository.get("missing") is None
