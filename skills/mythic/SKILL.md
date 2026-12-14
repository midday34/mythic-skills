---
name: mythic
description: Route Minecraft Mythic pack work, map plugin dependencies, plan staged changes and distinguish tested server behavior from configuration assumptions.
---

# Plan the change

Identify the requested deliverable, live or staged target, server build, plugin versions and editions from available files or a matching workspace skill. Resolve missing choices only if they change the design. Keep discussion and audits read-only. Work from the active pack and compare its IDs with older copies before proposing migration.

| Task | Workflow |
|---|---|
| Mobs, metaskills, variables, target selection | [MythicMobs](../mythicmobs/SKILL.md) |
| Custom items, hooks, data and lore | [Crucible](../mythiccrucible/SKILL.md) |
| Placeable objects, ownership and recovery | [Interactables](../mythic-interactables/SKILL.md) |
| Blueprint binding, states and encounters | [ModelEngine](../mythic-modelengine/SKILL.md) |
| Particles, sound and proximity | [Effects](../mythic-effects/SKILL.md) |
| Conditional HUD presets and rendering | [Tooltips](../mythic-tooltips/SKILL.md) |
| Protection, permissions, scripts and external commands | [Integrations](../mythic-integrations/SKILL.md) |
| Audit, diagnosis and delivery | [Validation](../mythic-validation/SKILL.md) |

Trace one interaction from trigger through target selection, mutation, feedback and cleanup. Find the smallest uncertain dependency and test it separately. Preserve unrelated commands, permissions, art and localization. For existing instances distinguish definition changes from saved data migration. Record the install order, what needs a restart, rollback and remaining tests.

Use the version-matched [MythicCraft wiki](https://git.mythiccraft.io/mythiccraft/MythicMobs/-/wikis/home) and installed examples. Record reproducible findings separately from chronological notes using the [evidence template](assets/evidence.md). Treat version scope as independent of evidence strength. Keep server names, absolute paths and policy decisions in local records.
