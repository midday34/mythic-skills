---
name: mythic-effects
description: Compose MythicMobs sound, particles, ambient auras and proximity effects with explicit audiences, timing and performance checks.
---

# Time effects by audience

Separate passive motion, entry, charge, impact, arrival and recovery. Mark tick, origin, world, recipients and cancellation for each. Sample a moving attachment at emission. Compare a static offset to the full animated range before using it. Check first-person visibility from near and far, reduced particle settings, resource availability and sound attenuation.

For proximity, compute eligible viewers once per interval when feasible. For each object keep a bounded set of viewer IDs. Play entry for new IDs, retain viewers to a slightly larger exit radius and expire records on exit, disconnect or unload. An object-wide cooldown suppresses the second visitor. Verify whether that is intended. Prevent duplicate aura registration after restore.

Estimate queries per second as active hosts times ticks per second divided by interval ticks. Multiply emissions by actual audience and effect count. For 100 hosts at 20 TPS with interval 10, budget 200 scans per second before per-player work. Check whether a targeted particle mechanic broadcasts again. Profile dense areas and empty chunks separately.

When effects disappear, trace timer, eligibility, origin, recipients and render settings in that order. For teleport effects capture the source before movement and resolve the destination after successful movement. Cancel remaining cues on failure.
