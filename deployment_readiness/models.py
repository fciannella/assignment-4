"""Core domain models for deployment readiness."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class ReadinessStatus(StrEnum):
    """Status vocabulary requested by the customer."""

    READY = "READY"
    IN_PROGRESS = "IN_PROGRESS"
    BLOCKED = "BLOCKED"


@dataclass(frozen=True, slots=True)
class ChecklistItem:
    """One task in a customer's deployment checklist."""

    item_id: str
    label: str
    required: bool
    is_complete: bool
    blocked_reason: str | None = None

    def __post_init__(self) -> None:
        if not self.item_id.strip():
            raise ValueError("item_id must not be empty")
        if not self.label.strip():
            raise ValueError("label must not be empty")
        if self.blocked_reason is not None and not self.blocked_reason.strip():
            raise ValueError("blocked_reason must not be blank")


@dataclass(frozen=True, slots=True)
class DeploymentProject:
    """A customer implementation and its current checklist."""

    project_id: str
    customer_name: str
    items: tuple[ChecklistItem, ...]

    def __post_init__(self) -> None:
        if not self.project_id.strip():
            raise ValueError("project_id must not be empty")
        if not self.customer_name.strip():
            raise ValueError("customer_name must not be empty")
        if not self.items:
            raise ValueError("items must not be empty")


@dataclass(frozen=True, slots=True)
class ReadinessReport:
    """The existing readiness response returned to implementation tools."""

    project_id: str
    completion_percentage: int
    ready: bool
    summary: str

    def __post_init__(self) -> None:
        if not self.project_id.strip():
            raise ValueError("project_id must not be empty")
        if not 0 <= self.completion_percentage <= 100:
            raise ValueError("completion_percentage must be between 0 and 100")
        if not self.summary.strip():
            raise ValueError("summary must not be empty")
