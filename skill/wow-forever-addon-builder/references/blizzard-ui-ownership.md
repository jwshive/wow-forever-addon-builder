# Blizzard UI ownership

Decide ownership before changing a Blizzard surface. For geometry, visibility,
input, and state transitions, identify whether Blizzard or the addon is the
authority.

## Classify the surface

- Passive presentation may allow narrow styling after verification.
- State-managed UI is repositioned or shown by Blizzard controllers.
- Protected UI restricts insecure changes, especially in combat.
- Secure UI requires approved templates, attributes, or state drivers.

`SetPoint`, `SetScale`, `SetParent`, or texture access does not prove that the
frame is safe to adopt.

## Architecture choices

Prefer addon-owned presentation frames when Blizzard owns native state. Use
addon-owned secure buttons for protected actions and verified proxies for utility
surfaces while retaining native backends where they own bindings, routing, or
context. Directly reskin native controls only when Blizzard does not reclaim
their geometry or visibility and live tests show stable behavior.

Repeated snap-back, cursor/mover divergence, resurfacing native controls, or an
ever-growing list of layout event hooks signals an ownership error. Stop adding
refreshes and move presentation ownership to addon-created surfaces.

## Validation

Test `/reload`, relog, target changes, keyboard and mouse actions, paging,
stance/form, pet, possess, vehicle, override, combat transitions, dragging,
scaling, orientation changes, locking, enable/disable, and reset/import paths as
applicable. State changes may update content and usability; they must not change
saved geometry unless the user requested a layout change.
