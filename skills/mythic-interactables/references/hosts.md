# Host selection

| Candidate | Check before adopting |
|---|---|
| Living mob | Spawn restrictions, AI, collision, invulnerability, cleanup plugins, unload persistence and base visibility during attachment |
| Armor stand | Equipment manipulation, damage and interaction events, stand protection and tracking |
| Display with interaction entity | Independent hitbox alignment, persistent link, orphan cleanup and supported triggers on both entities |
| Native furniture | Installed Crucible furniture backend, placement events, storage, break behavior and model compatibility |

A spawn restriction and a periodic cleanup task affect different lifecycle stages. Test initial spawn, region flag changes, chunk reload and full restart individually. Check the installed protection plugin's event handling before assuming an exemption. Avoid a global spawn policy change for a single host without reviewing its effect on other plugins.

Derive the destination from the clicked face and actual placement result. Center horizontal block coordinates with floor(value) + 0.5, including negative positions. Apply the defined mount height and yaw once. Verify support, rotation, hitbox, shadow and any protected footprint across a boundary.
