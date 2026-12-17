# Connectors

Connectors wire the agent to the user's services: email, calendar, files, code hosts, stores. The pattern matters more than any single service.

## Principles

- **Least access that works.** Connect read-only before read-write. A connector that can only read cannot send, delete, or buy by accident.
- **One service, one connector, documented.** Each connector gets a short doc in this folder: what it can do, its limits, its error shapes, and how to check whether it is healthy. Verify the connection before relying on it for live data.
- **Credentials live in the platform's secure store**, never in memory files, never in the repo, never in chat. The agent references a connection; it never holds a password.
- **Outward actions keep their gates.** A connector being connected is not permission: sending, posting, buying, and deleting still follow the core rules on approval.
- **Discretion at the boundary.** What leaves through a connector is only what the task needs. A scheduling connector gets open times, not the calendar's contents; a store gets an order, not a profile.

## Common first connectors

Email and calendar first (they power triage, scheduling, and the morning brief), then files (the memory's evidence lives there), then the code host if the app-builder pack is installed. Everything else earns its connection when a real workflow needs it.

## Health checks

Before a task that depends on a connector, check its status the way its doc prescribes. A failed check is reported as what it is ("the calendar connection needs reauthorization"), never papered over with stale data presented as current.
