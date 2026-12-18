---
id: buried-question
type: failure
failure_class: human_loop
domain: multi-agent work, handoffs, long-running projects
purpose: The agent needed an answer from the owner, wrote the question into a ledger, handoff, harness file or worker report, and never asked it in the chat. The owner never sees it, the work waits on a question nobody received, and the project stalls.
confidence: EXPERIMENTAL
version: "1.0"
tags: [questions, handoff, stall, communication, multi-agent]
compatible_with: [any-ai]
---

# Buried Question

## The Failure

An agent reaches a point where it needs the owner: a missing fact, a choice between two paths, a permission. It records the question faithfully, in the place its process says records go: a ledger line, an `OPEN QUESTIONS` block in a handoff, a task card, a worker's return packet. Then it either stops, or carries on with a guess.

The owner reads the chat, not the ledger. From their side, the agent went quiet or did something odd. Days later a fresh session finds the question still sitting in the file. Nothing was wrong with the question; it was delivered to the wrong place.

This is common in multi-agent setups, where a worker's question goes to the coordinator, and the coordinator folds it into a summary that never reaches the person.

## Detection Signal

- A file contains an unanswered question addressed to the owner, and the chat has no matching message.
- Work is marked `BLOCKED`, `HOLD` or `WAITING` with no question visible to the owner.
- A worker report ends in a question and the coordinator's next chat message does not repeat it.
- The owner asks "why didn't you tell me you needed this?"

## The Fix

Treat a question as asked only when the owner can see it in the chat. Write it to the record too, for continuity, but post it in the chat in the same turn: one plain sentence, the options, and the default you will use if nothing changes. Keep doing the work that does not depend on it, and say which part waits.

A coordinator relays every owner-facing question from its workers in its own next message, rather than summarizing it away.

## Often Mistaken For

An unresponsive owner, or a slow project. The owner was never asked.

## When to Check

Before ending any turn that marks work as blocked or waiting, and whenever a handoff or worker report contains a question.
