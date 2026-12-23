# Architecture Overview

## Problem

The platform must let a LangGraph agent discover and invoke tools from registered MCP servers at runtime without permanently binding those tools inside graph code.

## Initial architectural style

Use a modular monolith. It provides one deployment unit and simple transactions while preserving boundaries that can later become services if scale requires it.

## Main modules

- `api`: HTTP boundary, request validation, authentication integration, and correlation IDs.
- `agents`: LangGraph state, nodes, routing, and orchestration only.
- `mcp_gateway`: MCP connections, discovery, invocation, and transport normalization.
- `tool_registry`: persisted tool metadata, schema versions, and retrieval.
- `policy`: permissions, risk classification, and approval decisions.
- `execution`: timeout, retry, idempotency, redaction, and execution history.
- `db`: SQLAlchemy models, sessions, migrations, and repositories.
- `observability`: structured logging, traces, and metrics.

## Runtime flow

1. API creates an agent run.
2. LangGraph understands the request.
3. Tool registry returns authorized, relevant tools.
4. The model selects a candidate tool.
5. Policy engine evaluates permission and risk.
6. Sensitive calls interrupt for human approval.
7. Execution manager validates and invokes through the MCP gateway.
8. Results return to LangGraph for synthesis.
9. Run, policy, approval, execution, and audit records are persisted.

## Dependency rules

- Graph nodes do not use SQLAlchemy sessions.
- Graph nodes do not create MCP sessions.
- API routes do not invoke MCP tools directly.
- The MCP gateway does not decide business permissions.
- Secrets never enter graph state or model prompts.
- All tool executions pass through policy and execution services.

## Postponed infrastructure

Redis, workers, Kafka, Kubernetes, Terraform, and microservices are postponed until a measured requirement exists.
