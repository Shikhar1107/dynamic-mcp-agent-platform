# ADR 0002: Centralize MCP communication

- Status: Accepted

## Context

MCP connection lifecycles, transports, schemas, timeouts, errors, and credentials must not leak into graph nodes or API routes.

## Decision

All MCP discovery and invocation will pass through a centralized MCP gateway.

## Consequences

The gateway becomes the common integration point for connection management and result normalization. Authorization remains in the policy engine, while retries and execution records remain in the execution manager.
