# Quality Gate Scorecard — Self-Employment AI Agent

| Gate | Criteria | Status | Notes |
|---|---|---|---|
| G1 | Agent created with foundation model and clear instructions | Pass | Claude 3.5 Haiku, self-employment + weather scope |
| G2 | Action group successfully invokes Lambda with correct parameters | Pass | Validated with `city` (required) and `units` (optional) |
| G3 | Knowledge base returns grounded, cited responses | Pass | Verified with self-employment test query |
| G4 | Guardrail actively filters disallowed content | Pass | No-profanity guardrail applied and tested |
| G5 | Weather data reflects a live/production data source | **Fail** | Lambda uses placeholder logic, not a real weather API |
| G6 | Knowledge base content is production-vetted (not lab sample data) | **Fail** | Uses prerequisite lab's sample self-employment content |
| G7 | Resources cleaned up after validation to avoid ongoing cost | Pass | Agent, KB, guardrail, and Lambda deleted post-test |

**Overall Gate Status:** Conditional Pass — core orchestration, tool-calling, RAG, and
guardrail mechanics are fully functional and portfolio-ready; G5 and G6 are explicitly
flagged as lab-scope limitations rather than production gaps to be silently absorbed.
