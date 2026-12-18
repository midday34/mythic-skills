# Execution context

Write a row per hop before choosing placeholders. A targeter selects recipients. A caster substitution can change who owns variables and permissions.

| Hop | Caster | Trigger | Intended recipient |
|---|---|---|---|
| Entity interaction | Object | Clicking player | Trigger |
| Timer on object | Object | Verify or absent | Nearby entities filtered to players |
| Player runs a delegated view skill | Selected player | Original caster when explicitly reassigned | Self |

At each skill call trace the inherited entity or location targets. Inside the metaskill use inherited targets when they match the intended recipients. Override only where needed. Check nested calls, callbacks, conditions and trigger identity before removing an explicit targeter. Trace `delay 12` or `delay{ticks=12}` as a pause in the running sequence and `delay=12` as scheduling that mechanic independently. Recheck target validity after a wait.

For delegation, inspect the target of `sudoskill` and whether `setCasterAsTrigger=true` applies. Trace `@self`, `@trigger`, `@owner` and `@parent` independently. An entity's summoner need not be the stored item owner. Check which relationship survives loading. A condition on the caster cannot prove a permission on another recipient.

Probe caster and trigger identities with a single event and a known player. Add one targeter, then one condition. Compare recipients in Survival, Adventure, Creative and Spectator with and without operator status. For builds that filter Creative, try this inline selector suffix on a test mechanic and verify its actual audience.

```text
@EIR{r=6;targetall=true} ?@isplayer ?@!gamemode{m=SPECTATOR}
```

Broad selection raises query cost. Filter before delegating. Check direct trigger mechanics separately. Literal placeholder text indicates missing expansion or context. Compare a constant, an identity and one variable in the same mechanism before changing the stored value.
