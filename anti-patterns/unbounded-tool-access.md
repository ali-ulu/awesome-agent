# Anti-Pattern: Unbounded Tool Access

## Problem

An agent can access every file, command, tool, network, and secret.

## Why It Is Dangerous

A single prompt injection or planning mistake can mutate critical systems.

## Safer Alternative

Least privilege:

```text
allowed paths
forbidden paths
tool allowlist
network policy
secret policy
approval gates
```
