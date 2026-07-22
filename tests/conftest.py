from __future__ import annotations

from typing import Any, Callable

import pytest

from deployment_readiness.models import ChecklistItem, DeploymentProject


@pytest.fixture
def make_item() -> Callable[..., ChecklistItem]:
    def factory(**overrides: Any) -> ChecklistItem:
        values: dict[str, Any] = {
            "item_id": "sso",
            "label": "Configure SSO",
            "required": True,
            "is_complete": False,
            "blocked_reason": None,
        }
        values.update(overrides)
        return ChecklistItem(**values)

    return factory


@pytest.fixture
def make_project(make_item) -> Callable[..., DeploymentProject]:
    def factory(**overrides: Any) -> DeploymentProject:
        values: dict[str, Any] = {
            "project_id": "project-100",
            "customer_name": "Acme Manufacturing",
            "items": (make_item(),),
        }
        values.update(overrides)
        return DeploymentProject(**values)

    return factory
