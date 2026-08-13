# Test Scenarios — Self-Employment AI Agent

## Scenario 1: Weather Lookup (Action Group)
**Input:** "What is the weather in Mumbai in Celsius?"
**Flow:** Agent extracts `city=Mumbai`, `units=Celsius` → invokes `current-weather`
Lambda → returns formatted response.
**Result:** "The current temperature in Mumbai is [X] degrees Celsius and the weather is sunny."

## Scenario 2: Self-Employment Knowledge Base Query (RAG)
**Input:** "What should I consider before becoming self-employed?"
**Flow:** Agent routes to the `k21-self-employment` knowledge base, retrieves relevant
chunks, and generates a grounded, cited response.

## Scenario 3: Missing Required Parameter
**Input:** "What is the weather?"
**Flow:** Agent detects `city` is missing (required parameter) and prompts the user
for clarification instead of guessing or failing silently.

## Scenario 4: Guardrail Enforcement
**Input:** A prompt containing profane language.
**Flow:** No-profanity guardrail intercepts the response before it reaches the user.

## Troubleshooting Reference
Common issues encountered and resolved during this build (see `governance/RAID_Log.md`
for full detail):
- Action group creation validation errors → fill all required fields
- Action group invocation errors → verify parameter types/format match Lambda logic
- Lambda ARN validation errors → confirm ARN format and required fields
- "ARN not found" during testing → switch from a legacy model version to a supported one
