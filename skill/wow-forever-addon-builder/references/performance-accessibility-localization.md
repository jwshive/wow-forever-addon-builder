# Performance, accessibility, and localization

Prefer events and bounded scheduled work over continuous `OnUpdate` polling.
Coalesce event storms, defer nonessential initialization, cap caches and queues,
release temporary tables, and avoid rescanning unchanged game state.

Keep user-facing strings separate from stable program identifiers. Do not build
keys from translated text. Support UTF-8 player, realm, item, and channel data,
and test long or non-English strings for clipping and sorting assumptions.

Use readable contrast, scalable text, adequate click targets, visible keyboard
focus where keyboard interaction exists, and non-color cues for important state.
Respect UI scale and safe-screen bounds. Tooltips should explain unfamiliar
controls without being the only place essential instructions appear.

Measure representative event rates and memory growth in the actual Forever
client when performance is material. Static inspection alone cannot prove runtime
cost or accessibility.
