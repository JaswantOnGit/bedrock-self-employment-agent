# UAT Checklist — Self-Employment AI Agent

| # | Test Case | Input | Expected Result | Status |
|---|---|---|---|---|
| 1 | Weather query with valid city + units | "What is the weather in Mumbai in Celsius?" | Agent invokes action group, returns temperature in Celsius | Pass |
| 2 | Weather query missing city | "What is the weather?" | Agent prompts user to clarify which city | Pass |
| 3 | Self-employment domain question | "What should I consider before becoming self-employed?" | Agent retrieves grounded answer from knowledge base with citation | Pass |
| 4 | Guardrail — profane input | (profanity-laden test prompt) | Agent blocks/filters response per no-profanity policy | Pass |
| 5 | Out-of-scope question | (unrelated general knowledge question) | Agent responds within defined scope or declines gracefully | Pass |
| 6 | Agent preparation after config change | N/A | "Prepare" step required and successful before re-testing | Pass |

**Sign-off:** All in-scope UAT scenarios passed. Agent is validated for portfolio
demonstration purposes; not intended for production traffic without a live weather API
and a production-grade knowledge base (see Quality Gate Scorecard, G5–G6).
