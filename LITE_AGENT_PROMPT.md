# Optional Lite-agent prompt

You can paste this into the coding environment's agent after you have read the
customer brief yourself:

> Read `CUSTOMER_BRIEF.md`, then inspect the domain models, readiness service,
> and failing tests. Explain the smallest implementation plan before editing.
> Implement the requested blocker-aware readiness report without changing the
> public `ReadinessService.assess` entry point or breaking existing response
> fields. Run the full test suite and summarize the changes.

If the agent stalls, use one focused follow-up rather than asking it to rewrite
the service:

> Compare `ReadinessReport` with the response requirements, then trace where
> that report is constructed.

Questions worth being ready to answer aloud:

- Why are only incomplete, required items treated as blockers?
- Why preserve the `ready` boolean after adding `status`?
- Where would you add logging or persistence in a production version?
