# Roadmap

Committed public work. Each item closes in the release that ships it.

- **R1** Write a per-conversation HTML view alongside the JSONL export. Done when: a real export writes the HTML view into the companion from the same verified snapshot as the JSONL.
- **R2** Recover the field key offline from the database alone, without observing the running client. Done when: a real snapshot yields a key that passes the same evidence checks with no Frida attach.
- **R3** Export richer message types (images, replies, forwarded cards) beyond plain text. Done when: a real export includes at least one non-text type whose schema is documented in reference/reverse-engineering.md.
