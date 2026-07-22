"""Tests for the blocker capability requested in CUSTOMER_BRIEF.md."""

from __future__ import annotations

from deployment_readiness.models import ReadinessStatus
from deployment_readiness.project_repository import ProjectRepository
from deployment_readiness.readiness_service import ReadinessService


def assess(project):
    return ReadinessService(ProjectRepository([project])).assess(project.project_id)


def test_incomplete_required_item_without_blocker_is_in_progress(
    make_item, make_project
):
    report = assess(make_project(items=(make_item(is_complete=False),)))

    assert report is not None
    assert report.status == ReadinessStatus.IN_PROGRESS
    assert report.blockers == ()
    assert report.next_action == (
        "Complete the remaining required checklist items."
    )


def test_blocked_required_item_makes_project_blocked(make_item, make_project):
    project = make_project(
        items=(
            make_item(
                label="Approve production network access",
                blocked_reason="Waiting for customer security",
            ),
        )
    )

    report = assess(project)

    assert report is not None
    assert report.status == ReadinessStatus.BLOCKED
    assert report.ready is False
    assert report.blockers == (
        "Approve production network access: Waiting for customer security",
    )
    assert report.next_action == "Resolve blocked required checklist items."


def test_multiple_blockers_keep_checklist_order(make_item, make_project):
    project = make_project(
        items=(
            make_item(
                item_id="network",
                label="Approve network access",
                blocked_reason="VPN request pending",
            ),
            make_item(
                item_id="data",
                label="Load sample data",
                blocked_reason="Export not received",
            ),
        )
    )

    report = assess(project)

    assert report is not None
    assert report.blockers == (
        "Approve network access: VPN request pending",
        "Load sample data: Export not received",
    )


def test_completed_item_with_old_blocked_reason_is_not_a_blocker(
    make_item, make_project
):
    project = make_project(
        items=(
            make_item(
                is_complete=True,
                blocked_reason="Historical note that has been resolved",
            ),
        )
    )

    report = assess(project)

    assert report is not None
    assert report.status == ReadinessStatus.READY
    assert report.blockers == ()


def test_blocked_optional_item_does_not_block_readiness(make_item, make_project):
    project = make_project(
        items=(
            make_item(item_id="required", is_complete=True),
            make_item(
                item_id="optional",
                required=False,
                blocked_reason="Trainer unavailable",
            ),
        )
    )

    report = assess(project)

    assert report is not None
    assert report.status == ReadinessStatus.READY
    assert report.ready is True
    assert report.blockers == ()
    assert report.next_action == "Proceed with deployment."


def test_ready_report_uses_ready_status_and_next_action(make_item, make_project):
    report = assess(make_project(items=(make_item(is_complete=True),)))

    assert report is not None
    assert report.status == ReadinessStatus.READY
    assert report.ready is True
    assert report.next_action == "Proceed with deployment."


def test_summary_includes_status_value(make_item, make_project):
    report = assess(make_project(items=(make_item(is_complete=False),)))

    assert report is not None
    assert ReadinessStatus.IN_PROGRESS.value in report.summary
