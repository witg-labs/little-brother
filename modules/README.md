# Modules

Thinking frameworks that load only when their domain is in play. This is the token conservation rule expressed as architecture: the core files stay lean, and a module's full text enters the conversation only when a topic actually needs it.

| Module | Domain | Default |
|---|---|---|
| `rationalist-framework.md` | Epistemic and decision analysis: Bayesian updating, bias checks, expected value | Off |
| `wealth-module.md` | Wealth, business, and cost topics: leverage point first, blueprint, actionable fragments | Off |
| `app-builders.md` | Building software with AI builders: changelog and README standard, format and versioning options, entry written the day a change verifies live | Off |

To enable one, tell your agent: "Load the rationalist module whenever we are analyzing a decision." The agent records that instruction in `memory/AGENTS.md` and follows it from then on.

Write your own modules the same way: one file per domain, a clear statement of when it applies, and rules stated as checks the agent can actually perform. A module that cannot change an answer is decoration; delete it.
