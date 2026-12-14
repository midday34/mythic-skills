---
name: mythic-interactables
description: Design persistent Mythic furniture and interactive devices with protected placement, ownership, interactions, dismantling and reload recovery.
---

# Object lifecycle

Select the host before committing to a placement mechanic. Check [host tradeoffs](references/hosts.md) against the required click paths and protection rules. Trace [handoffs](references/transactions.md) between the stack, provisional entity, persistent object and returned stack.

Separate placement, use, editing, approval, removal and pickup permissions. A public interaction does not imply public removal. Store the owner's stable ID independently of the visible name. Explicitly decide whether administrative removal transfers ownership or only controls pickup. Define behavior for unbound, privately bound and public administrative objects only where requested.

Record durable data, its schema revision and the recovery path for existing objects. Verify a fresh item and an older item, adjacent installations, two simultaneous users, a failed permission check, restart, and a complete removal cycle. Inspect returned item data and pickup eligibility separately.
