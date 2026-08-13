# Project Charter — Self-Employment AI Agent (Amazon Bedrock)

## Project Overview
Design and deliver a production-pattern conversational AI agent on Amazon Bedrock that
answers self-employment questions from a curated knowledge base and retrieves real-time
weather data via an AWS Lambda-backed action group, governed by content guardrails.

## Business Case
Organizations exploring generative AI agents need a repeatable reference implementation
that demonstrates orchestration, tool-calling (action groups), retrieval-augmented generation
(knowledge base), and responsible-AI controls (guardrails) in a single deployable pattern.

## Objectives
- Stand up a Bedrock agent using Claude 3.5 Haiku as the foundation model
- Enable the agent to invoke an AWS Lambda function for real-time weather lookups
- Integrate a self-employment knowledge base for domain-specific Q&A (RAG)
- Apply a no-profanity guardrail to keep interactions safe and compliant
- Validate functionality through structured test scenarios

## Scope
**In scope:** Agent creation, action group + Lambda integration, knowledge base wiring,
guardrail configuration, functional testing, governance documentation, cleanup/teardown.

**Out of scope:** Multi-agent orchestration, production weather API integration,
front-end client application, CI/CD pipeline.

## Stakeholders
| Role | Responsibility |
|---|---|
| AI Project Manager (Jaswant Singh) | Delivery ownership, governance, documentation |
| End User | Consumes agent responses via Test Console |

## Success Criteria
- Agent correctly routes weather queries to the Lambda action group
- Agent correctly retrieves self-employment answers from the knowledge base
- Guardrail successfully filters disallowed content
- All resources documented and safely decommissioned post-validation

## Timeline
Single-session build and validation lab (~1–2 hours), documented for portfolio reuse.

## Assumptions & Constraints
- AWS Free Tier account with Bedrock model access enabled for Claude 3.5 Haiku
- Weather data is simulated (Lambda placeholder logic), not a live weather API
- No production data or PII involved
