# Transfer and recovery

1. Capture the player's identity, interaction hand, stack identity, amount, point and operation token. Reject duplicate hand events. Keep a provisional host inert.
2. Check [territory access](../../mythic-integrations/SKILL.md) for the actual location. An unavailable check and an explicit denial need separate diagnostics. Authorization must belong to this operation.
3. Revalidate the stack, rights and location at commit. Copy durable fields. Only consume after placement is confirmed. Avoid a delay between final comparison and consumption. Remove the provisional host on failure. If interrupted after consumption, reconcile by operation ID before any refund.
4. During use lock out conflicting edits or removal. Check actor, destination revision and host existence at the effect tick. On load restore the display and exactly one ambient task. Resolve incomplete actions without reissuing rewards.
5. On removal block duplicate requests, snapshot current data and choose one return path. Check native drops, inventory capacity and pickup restrictions. Persist a receipt if supported. When delivery is ambiguous quarantine the operation for reconciliation. Never blindly retry both a drop and a grant.

For pickup failures inspect the entity owner, pickup delay, player UUID, serialized stack and third-party event cancellation. Drop an ordinary item at the same location with the same player as a control.
