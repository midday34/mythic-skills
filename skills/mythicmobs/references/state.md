# State and timing

For each value list writer, reader, scope, type, default, expiry, persistence and reset. Keep per-viewer values on the viewer with an object identity and expiry. Store durable state on a supported persistent host. Keep invocation-local values inside the call that owns them. Check the installed version's variable serialization before relying on restart survival.

Separate empty, pending and approved destinations when approval is required. Editing a destination invalidates earlier approval. Recheck the authorized destination revision and player at the pulse. Keep a canonical world identifier separate from the translated display name. Compare negative coordinates using the agreed rounding rule. Verify dimension keys and world availability on both legs of a transfer.

Acquire a busy flag before the first delay. Give the activation a unique generation or token. After each delay confirm that the current generation still owns the object and release only its own lock. Test quit, unload, removal and restart mid-action. Rebuild transient timers on load without replaying purchase, placement, damage or rewards. Test with two users in the same tick.
