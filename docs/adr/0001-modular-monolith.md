# ADR 0001: Start as a modular monolith

- Status: Accepted

## Context

The platform has several domains but no demonstrated need for independent scaling or deployments.

## Decision

Build one deployable FastAPI application with explicit internal module boundaries and PostgreSQL persistence.

## Consequences

Local development, transactions, testing, and deployment remain simple. Boundaries must be enforced through interfaces and dependency rules so future extraction remains possible.
