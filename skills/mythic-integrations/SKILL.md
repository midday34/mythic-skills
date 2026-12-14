---
name: mythic-integrations
description: Connect Mythic packs to WorldGuard, Towny, Skript, skript-reflect, PlaceholderAPI, menu grants, permissions and command providers.
---

# Check plugin boundaries

Inventory required and optional dependencies, versions, startup order, registered commands and execution identity. Confirm whether the chosen Mythic or furniture trigger actually fires a cancellable placement event. A successful entity spawn alone says nothing about the player's building rights.

## Territory decisions

- WorldGuard: evaluate the intended action for the actual player at the final block in the correct world. Use the supported region query and session bypass API for that build. Include region priorities, membership and global flags. Separate build rights from mob-spawn policy.
- Towny: distinguish disabled worlds, wilderness, claimed plots and unknown results. Query the configured action and representative material. Confirm the desired wilderness policy independently. A break restriction need not imply a placement restriction.
- Combine applicable decisions explicitly. A WorldGuard bypass grants no implicit Towny bypass. If a required result is missing, abort protected placement with a distinct diagnostic. Test allowed land, protected wilderness, a foreign plot, a permitted plot and a boundary from both sides.

## Script bridges

When a console bridge is needed, declare `executable by: console` in Skript. Pass validated IDs. Resolve online player, provisional entity, world and location on the server. Correlate any returned tag with a fresh operation. Reject stale or missing results before consumption. Confirm sync execution and plugin availability. For reflection, log raw values and runtime types alongside the final decision. Compare explicit booleans, including null, in a small test before rollout.

## Other providers

- For vanilla commands use explicit providers such as `minecraft:tp` when aliases conflict. Separate dimension resource keys from world names. Keep external commands configurable. Avoid interpolating arbitrary display text into console commands.
- For menu purchases trace the effective recipient, grant count, inventory capacity, failed charge and retry. Compare with direct console issue. Test permissions as a regular account.
- For PlaceholderAPI check expansion registration, parse a constant and a dynamic token for the same viewer, then check consumer caching. Keep raw values separate from translated UI.
