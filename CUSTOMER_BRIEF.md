# Customer request: surface deployment blockers

Our implementation managers use the readiness service before scheduling a
customer go-live. The completion percentage is useful, but an unfinished
checklist currently looks the same whether our team is still working or is
waiting on the customer.

Checklist items already include an optional `blocked_reason`. We need the
readiness report to use it.

## Decision rules

Every report must have one of the status values already defined in the starter
code:

- `READY`: every required checklist item is complete.
- `BLOCKED`: at least one incomplete, required item has a non-empty
  `blocked_reason`.
- `IN_PROGRESS`: required work remains, but none of it is blocked.

A blocked optional item must not prevent a project from being `READY` and must
not be included in the report's blockers.

## Response requirements

Extend the existing readiness report with:

- `status`: the decision status.
- `blockers`: a tuple of human-readable strings for blocked required items, in
  checklist order. Format each as `"<item label>: <blocked reason>"`.
- `next_action`: one of these exact messages:
  - `READY`: `"Proceed with deployment."`
  - `IN_PROGRESS`: `"Complete the remaining required checklist items."`
  - `BLOCKED`: `"Resolve blocked required checklist items."`

Preserve the existing fields and semantics:

- `completion_percentage` still counts all checklist items.
- `ready` is `True` only when the status is `READY`.
- `summary` remains human-readable and should include the status value.

Keep this integrated into `ReadinessService.assess`. No separate script or new
infrastructure is needed.
