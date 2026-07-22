"""Representative projects for local experimentation."""

from __future__ import annotations

from .models import ChecklistItem, DeploymentProject


SAMPLE_PROJECTS: tuple[DeploymentProject, ...] = (
    DeploymentProject(
        project_id="acme-rollout",
        customer_name="Acme Manufacturing",
        items=(
            ChecklistItem("sso", "Configure SSO", True, True),
            ChecklistItem(
                "network",
                "Approve production network access",
                True,
                False,
                "Waiting for the customer security team",
            ),
            ChecklistItem("training", "Schedule admin training", False, False),
        ),
    ),
)
