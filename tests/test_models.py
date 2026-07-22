from __future__ import annotations

import pytest

from deployment_readiness.models import ChecklistItem, DeploymentProject


def test_checklist_item_requires_an_id():
    with pytest.raises(ValueError, match="item_id"):
        ChecklistItem("", "Configure SSO", True, False)


def test_blank_blocked_reason_is_rejected():
    with pytest.raises(ValueError, match="blocked_reason"):
        ChecklistItem("sso", "Configure SSO", True, False, "  ")


def test_project_requires_at_least_one_item(make_item):
    with pytest.raises(ValueError, match="items"):
        DeploymentProject("project-100", "Acme Manufacturing", ())
