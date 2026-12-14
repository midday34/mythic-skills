---
name: mythic-tooltips
description: Build and debug Tooltips plugin presets, conditional HUDs, PlaceholderAPI text, custom frames, layout drift and title conflicts.
---

# Conditional HUD

Check the installed [Tooltips documentation](https://tooltips.gitbook.io/tooltips), theme files and renderer version. Distinguish the floating HUD from inventory item tooltip components.

1. Make a truth table for aim, distance, object ID, state, viewer role and stale data. Ensure at most one matching preset per slot. Where Mythic publishes viewer variables, include the viewed object and expiry. Test moving between adjacent objects.
2. Start with constant text and the default theme. For supported presets try `'||<white>Destination</white>||'` and a quoted space for a blank line. Verify supported tags, custom fonts, placeholder expansion and refresh cadence separately. Test the actual expansion on the server. An unresolved token changes width.
3. Compare the longest localized string, negative coordinates, widest world label and owner name using rendered glyph widths. Count blank lines. Record source PNG size, rendered scale, baseline, padding, separators and line count. Verify the generated resource pack at multiple GUI scales.
4. Measure frame midpoint and text midpoint separately against the screen center using native screenshots. For stable offsets try one adjustment at a time. For jumping positions first freeze dynamic values and isolate competing presets. Add a visible revision marker. Alternating old and new markers after reload indicate overlapping output. Compare a clean restart and inspect scheduler exceptions before modifying the texture.
5. Test title and subtitle overlap while looking at the object, looking away and arriving facing another object. If both systems use the same display channel, sequence their visibility and verify the actual duration. Remove probes before packaging.
