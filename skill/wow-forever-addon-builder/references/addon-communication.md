# Addon communication

Treat every received addon message as untrusted input.

Choose a collision-resistant prefix within client limits. Define a versioned
message envelope, supported message types, field types, maximum sizes, enum
values, sender/channel expectations, and compatibility behavior before adding
handlers.

Reject malformed, oversized, unsupported, unexpected-origin, or rate-excessive
messages before dispatch. Bound queues, fragments, caches, retries, and logging.
Never allow a remote message to trigger publication, filesystem changes,
privileged actions, destructive account changes, or unsafe protected-frame work.

Test mixed protocol versions, truncation, invalid encodings, message floods,
unknown senders, duplicated fragments, reordering, and unavailable player data.
Do not log private message contents or identifiers unnecessarily.
