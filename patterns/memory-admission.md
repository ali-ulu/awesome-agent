# Pattern: Memory Admission Gate

## Problem

Agents may write incorrect, sensitive, temporary, or malicious information into long-term memory.

## Solution

Every long-term memory write must pass an admission gate.

The gate checks:

- Is the memory useful beyond this session?
- Is it allowed by user/project policy?
- Does it contain PII or secrets?
- Is it supported by evidence?
- Does it conflict with existing memory?
- Is human approval required?

## Decision

- `ALLOW`: store memory.
- `DENY`: discard.
- `ESCALATE`: ask human owner.

## Receipt

Store memory admission decisions as receipts.
