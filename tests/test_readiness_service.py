from __future__ import annotations

from deployment_readiness.project_repository import ProjectRepository
from deployment_readiness.readiness_service import ReadinessService


def build_service(project) -> ReadinessService:
    return ReadinessService(ProjectRepository([project]))


def test_unknown_project_returns_none(make_project):
    service = build_service(make_project())

    assert service.assess("missing") is None


def test_all_required_items_complete_is_ready(make_item, make_project):
    project = make_project(
        items=(
            make_item(item_id="sso", is_complete=True),
            make_item(item_id="network", is_complete=True),
        )
    )

    report = build_service(project).assess(project.project_id)

    assert report is not None
    assert report.ready is True


def test_incomplete_optional_item_does_not_prevent_readiness(
    make_item, make_project
):
    project = make_project(
        items=(
            make_item(item_id="sso", is_complete=True),
            make_item(
                item_id="training",
                required=False,
                is_complete=False,
            ),
        )
    )

    report = build_service(project).assess(project.project_id)

    assert report is not None
    assert report.ready is True
    assert report.completion_percentage == 50


def test_completion_percentage_counts_all_items(make_item, make_project):
    project = make_project(
        items=(
            make_item(item_id="one", is_complete=True),
            make_item(item_id="two", is_complete=True),
            make_item(item_id="three", is_complete=False),
        )
    )

    report = build_service(project).assess(project.project_id)

    assert report is not None
    assert report.completion_percentage == 67


def test_summary_names_customer_and_progress(make_item, make_project):
    project = make_project(
        customer_name="Northstar Health",
        items=(make_item(is_complete=False),),
    )

    report = build_service(project).assess(project.project_id)

    assert report is not None
    assert "Northstar Health" in report.summary
    assert "0%" in report.summary
