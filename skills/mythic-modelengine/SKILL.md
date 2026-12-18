---
name: mythic-modelengine
description: Bind ModelEngine blueprints to MythicMobs entities, schedule animation states, synchronize encounters and diagnose persistence or playback issues on the server.
---

# Runtime binding

Read the exported model ID, attachment names, available states, duration, override and loop modes. Check generated resource assets separately from blueprint registration. Keep rig changes in a model-authoring workflow.

- Confirm host visibility, scale, facing, collision, shadow and interaction volume on spawn and load. Inspect save behavior before attaching again. Prevent duplicate active models and stale states.
- For a continuous background loop, verify the state machine, priority, blend ticks, override and empty-channel behavior against the installed [ModelEngine documentation](https://wiki.mythiccraft.io/modelengine). Test both idle and mid-loop entry. A candidate R4 pattern for a compatible non-override clip with independent tracks follows.
- Record clip duration and event ticks relative to state entry. At constant speed divide the clip tick by speed and choose an explicit rounding rule. Account for scheduling offsets. The delay after a pulse is the remaining duration. Avoid firing the same effect from both script keys and a scheduled skill.

```yaml
Skills:
  - model{mid=example_device;usm=true;save=true;lockyaw=true;lockpitch=true} @self ~onSpawn
```

In a separate interaction skill for a two-second clip at unit speed with a midpoint cue:

```yaml
Skills:
  - state{mid=example_device;s=open;priority=2;li=0;lo=0;zero=false} @self
  - delay 20
  - skill{s=ExamplePulse} @self
  - delay 20
  - skill{s=ExampleRelease} @self
```

Keep explicit priority, blend, speed and empty-channel settings when they protect observed behavior. Check retiming against the actual cue and recovery ticks even when the total duration is unchanged. Review shared phases before consolidating similar sequences.

Define the referenced skills and cancellation guards in the receiving pack. Verify the effect against recorded playback. Recheck after retiming and when a default state competes. For encounters use [phase and cleanup checks](references/encounter.md) and an [ability sheet](assets/ability.md).

For variants, map each model ID to its available actions, default states and optional parts. Check installed support for `defaultstate` and `submodel` before use. Distinguish a temporary action from changing the default locomotion clip. Record how to restore defaults, remove temporary parts and prevent duplicates on interruption, phase exit, reload and respawn. Share the event logic only when targets and cue ticks agree. A separate hit callback should recheck eligibility at contact and fire once per intended hit.
