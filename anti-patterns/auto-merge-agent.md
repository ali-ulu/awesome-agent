# Anti-Pattern: Auto-Merge Agent

## Problem

An agent merges its own PR by default.

## Why It Is Dangerous

The same system that produced the change becomes the final authority.

## Safer Alternative

Agents may open PRs. Independent review and human approval decide merge.
