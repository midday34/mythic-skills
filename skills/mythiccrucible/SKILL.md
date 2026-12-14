---
name: mythiccrucible
description: Configure MythicCrucible items, use and inventory triggers, custom model components, persistent item data, display and shared lore templates.
---

# Item lifecycle

Inspect the generated stack alongside the YAML. Compare a clean give, a shop purchase and a restored stack. Record material, stack size, item identity, custom data types and components. Match syntax to the installed [Crucible documentation](https://git.mythiccraft.io/mythiccraft/mythiccrucible/-/wikis/home).

For builds accepting typed model data, this fragment chooses string index zero. Check the resulting component even if the item is visible.

```yaml
ExampleDevice:
  Id: PAPER
  Options:
    StackSize: 1
    ItemModel: demo:devices
  CustomModelData:
  - string/lens
  TooltipStyle: demo:metal
```

Match ItemModel to the client definition. Compare string values with select cases and numeric values with range dispatch thresholds. An item tooltip style is independent of a floating HUD. Check client resource reload logs before changing item IDs.

- Test creation, inventory move, hold, use, alternate hand and drop independently. Console issue may lack player context. Inspect raw data for unexpanded placeholders before relying on names or UUIDs. If binding on first placement is allowed, commit it only after successful authorization.
- For unique items verify the same instance and amount before mutation. Keep durable fields in typed data. Render owner labels and coordinates from them. Compare the returned item after a [placement round trip](../mythic-interactables/SKILL.md).
- For shared lore, trace the template reference and conditional lines for every variant. Keep one owner for common text. Explicitly reset style before unbold values, for example `&f&lX: &r&b42` on legacy renderers. Test blank lines, missing fields, existing stacks and lore refresh. Verify each renderer separately before mixing formatting systems.
