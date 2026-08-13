# Self-Employment AI Agent — Amazon Bedrock

**Action Groups • Knowledge Bases (RAG) • Guardrails**

An intelligent conversational agent built on **Amazon Bedrock** that answers
self-employment questions using a retrieval-augmented knowledge base and fetches
real-time weather data through an AWS Lambda-backed action group — with a
no-profanity guardrail enforcing safe, compliant interactions.

![Architecture Diagram](architecture/architecture-diagram.jpg)

## 🎯 Project Overview

This project demonstrates an end-to-end Bedrock Agent delivery pattern:

- **Foundation model:** Claude 3.5 Haiku (Anthropic, via Amazon Bedrock)
- **Action Group:** AWS Lambda function (`current-weather`) that returns weather
  for a specified city and unit (Fahrenheit/Celsius)
- **Knowledge Base:** RAG-enabled vector store for self-employment Q&A
- **Guardrail:** No-profanity content policy applied at the agent level
- **Governance:** Full project management artifact suite (see `/governance`)

## 🧱 Architecture

1. User submits a query to the agent
2. Bedrock orchestration layer determines intent (weather vs. self-employment)
3. **Weather intent** → routed to the `current-weather` action group → Lambda function
4. **Self-employment intent** → routed to the knowledge base for grounded retrieval
5. Guardrail evaluates the response before it's returned to the user
6. Response is returned via the Bedrock Test Console / client application

## 📁 Repository Structure

```
bedrock-self-employment-agent/
├── README.md
├── architecture/
│   └── architecture-diagram.svg
├── lambda/
│   └── weather_lambda.py          # Action group handler
├── governance/
│   ├── Project_Charter.md
│   ├── RAID_Log.md
│   ├── RACI_Matrix.md
│   ├── Quality_Gate_Scorecard.md
│   └── UAT_Checklist.md
└── docs/
    └── test-scenarios.md
```

## ⚙️ Setup Summary

1. Create a Bedrock Agent (`Self-Employment`) using Claude 3.5 Haiku
2. Add instructions scoping the agent to self-employment + weather queries
3. Create an action group (`current-weather`) with `city` (required) and
   `units` (optional) parameters, backed by `lambda/weather_lambda.py`
4. Attach a pre-built self-employment knowledge base
5. Apply a no-profanity guardrail
6. Prepare and test the agent via the Bedrock console

## ✅ Sample Test Queries

| Query | Routed To | Result |
|---|---|---|
| "What is the weather in Mumbai in Celsius?" | Action Group → Lambda | Returns simulated temperature and conditions |
| "What should I consider before becoming self-employed?" | Knowledge Base (RAG) | Returns grounded, cited guidance |

## 📸 Screenshots

| Screenshot | Description |
|---|---|
| ![Lambda code editor](docs/screenshots/01-lambda-code-editor.jpg) | Lambda function editor — `current-weather` handler, deployed |
| ![Lambda full code](docs/screenshots/02-lambda-code-full.jpg) | Full Lambda handler source with docstring |
| ![Action group parameters](docs/screenshots/03-action-group-parameters.jpg) | Action group parameters — `city` (required), `units` (optional) |
| ![Agent overview](docs/screenshots/04-agent-overview.jpg) | Agent overview — status, ARN, and permissions |
| ![Self-employment test response](docs/screenshots/05-test-self-employment-response.jpg) | Knowledge base test — grounded self-employment answer |
| ![Weather test response](docs/screenshots/06-test-weather-response.jpg) | Action group test — live weather response for Mumbai |

## 📋 Governance Artifacts

Delivery was managed with a full PM governance suite, including honest gap
tracking rather than omission of limitations:

- [Project Charter](governance/Project_Charter.md)
- [RAID Log](governance/RAID_Log.md)
- [RACI Matrix](governance/RACI_Matrix.md)
- [Quality Gate Scorecard](governance/Quality_Gate_Scorecard.md)
- [UAT Checklist](governance/UAT_Checklist.md)

## ⚠️ Known Limitations

- The Lambda function uses **placeholder weather logic**, not a live weather API
- The knowledge base uses **lab-provided sample content**, not a production-vetted corpus

These are flagged explicitly in the Quality Gate Scorecard (G5, G6) rather than
presented as production-ready.

## 🧹 Cleanup

All resources (agent, knowledge base, guardrail, Lambda function) were deleted
after validation to avoid ongoing AWS charges — see teardown notes in the
Project Charter.

## 🙏 Acknowledgments

Lab structure and prerequisite content adapted from [K21Academy](https://k21academy.com)'s
hands-on AWS AI/ML lab series.

---
**Delivered by:** Jaswant Singh, PMP® | AWS Certified AI Practitioner
[LinkedIn](https://www.linkedin.com/in/jaswant-singh-pmp/) | [GitHub](https://github.com/JaswantOnGit)
