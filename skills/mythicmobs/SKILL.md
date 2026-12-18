---
name: mythicmobs
description: Author and troubleshoot MythicMobs mobs, triggers, skill chains, targeters, condition branches, variables and persistent state in YAML.
---

# Trace execution

Locate the loaded pack root, usually a named directory under MythicMobs/Packs. Inventory Items, Mobs, Skills and template files including shared packs. Search by definition ID and every caller before renaming. Avoid loading an old and new copy together. Match case and the naming rules of the installed loader.

Follow the [pack conventions](../mythic/SKILL.md) when authoring. Keep short linear actions together. Extract a metaskill for reuse, an independent trigger, guarded branch, callback or cancellation boundary. Review one-line forwarding chains for hidden target changes or external callers before inlining. Prefer parameters with a known purpose and retain explicit defaults that protect version-sensitive behavior.

1. Specify the mob type, baseline behavior and relevant events. Separate initialization of new entities from restoration. Select only the triggers the installed plugin and host entity support.
2. Map [execution context](references/context.md) before writing nested skills. Evaluate conditions where their required subject exists. Follow both the true and false paths. Keep mutations out of display checks.
3. Define [state lifetime](references/state.md) and cleanup. Check cancellation, re-entry and partial failure. For long actions identify the exact tick at which each side effect commits.
4. [Audit](../mythic-validation/SKILL.md) references and verify load logs, trigger delivery and observable results separately.

Minimal event probe for a compatible build, placed on a test mob under Skills. Remove after testing.

```yaml
Skills:
  - message{m="Interaction received"} @trigger ~onInteract
```

A missing message can mean the target was filtered. Compare a separate server log marker at trigger entry before blaming the event.
