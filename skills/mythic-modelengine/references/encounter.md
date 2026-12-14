# Encounter checks

## State transitions

Draw the paths from spawn to active phases, intermissions, defeat and reset. For each edge identify who owns the condition, when it is evaluated, which actions may finish and which pending events must stop. Define a tie-breaker for simultaneous conditions. Make cleanup safe to repeat.

For summoned objectives, distinguish living entities, defeated bodies and consumed bodies. Decide what happens if the last summon dies while the boss is moving toward another one. Test despawn, lost targets, inaccessible objectives, reset and player disconnect during a grab. Release passengers and clear temporary invulnerability, entities and terrain changes on every applicable exit.

## Readability and timing

Work backward from the player's last useful response. A distant warning must remain visible through other effects. Check overlap with other attacks, target selection under crowding, and whether control effects remove all opportunities to respond.

At speed 1 and 20 TPS, contact at 1.2 seconds maps to clip tick 24. A delayed area event six ticks later maps to tick 30. A traveling effect has a release tick and a variable arrival time. Record scheduling offsets and verify the actual state start, blending, target lock and impact in game. Recheck cues after timing changes.

## Balance and verification

Record damage units explicitly. In standard Minecraft health units one heart is two health points. Specify mitigation, shields, immunity, lethal-hit exceptions and hitbox priority. Check whether overlapping body and weak-point queries can resolve the same hit twice. Test minimum and maximum intended survivability, edge-of-area cases, isolated targets and dense groups. Measure per-player damage and event counts when each hit creates another area effect. Verify costs with simultaneous summons, temporary geometry, effects and sound.
