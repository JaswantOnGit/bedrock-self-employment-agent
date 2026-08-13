# RAID Log — Self-Employment AI Agent

## Risks
| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R1 | Agent invokes wrong/stale Lambda ARN due to multiple similarly-named functions | Medium | Medium | Standardize naming, delete unused Lambdas before deployment |
| R2 | Foundation model access not enabled in target AWS region | Low | High | Confirm model access in Bedrock console before agent creation |
| R3 | Weather Lambda uses placeholder logic, not a real data source | High | Low | Documented explicitly as a known limitation (see Assumptions) |

## Assumptions
- A1: AWS Free Tier credits are sufficient to cover Bedrock, Guardrails, and Lambda usage
- A2: The self-employment knowledge base was pre-populated per the prerequisite lab
- A3: Test queries are representative of expected production usage patterns

## Issues
| ID | Issue | Status | Resolution |
|---|---|---|---|
| I1 | "This site cannot be reached" when viewing Lambda from Bedrock console | Resolved | Reduced Lambda clutter; re-opened console tab per troubleshooting guide |
| I2 | Action group creation validation error (missing function name) | Resolved | Completed all required parameter fields before submission |
| I3 | "ARN not found" error during agent test | Resolved | Updated agent to a currently-supported (non-legacy) model version |

## Dependencies
| ID | Dependency | Status |
|---|---|---|
| D1 | Self-employment knowledge base (prerequisite lab) | Fail — placeholder/lab content, not a production-grade corpus |
| D2 | IAM execution role auto-created for the agent | Pass |
| D3 | Lambda resource-based policy allowing Bedrock invocation | Pass |

**Note on honesty in reporting:** Item D1 is intentionally marked **Fail** rather than
omitted — the knowledge base used here is lab-provided sample content, not a
production-vetted corpus, and this project does not claim otherwise.
