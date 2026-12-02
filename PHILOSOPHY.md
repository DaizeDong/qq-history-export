# qq-history-export Design Philosophy

qq-history-export optimizes for an archive you can trust: every exported message was decoded with
a key that independent evidence confirms, from one database snapshot that did not change while it
was checked.

## What It Will Not Trade Away

It will not trade correctness for coverage. When the evidence is missing, the snapshot moves or a
single supported row fails to decode, it refuses and keeps the previous archive instead of writing
a plausible but unverified one. It will not trade privacy for convenience: chat data never has a
home in the public tool repository.

## Boundaries

It exports plain text rows from the documented classic mobile QQ schema (`com.tencent.mobileqq`,
the pre-NT 8.x line) on a device that is already rooted. QQ NT, attachments and other message
types are out of scope. It does not root devices, patch the client, or start or stop applications.

## Principles

### Key Evidence Is Independent of Decoding Coverage

A wrong repeating XOR key can still yield valid UTF-8, so a high decoding rate says nothing about
whether the key is right. The key must reproduce two distinct known plaintext messages, each
spanning at least two key periods, and must decode the owner and sender fields to the selected
account, all bound to the database hash. The period is detected from that evidence, never assumed
from an earlier installation. This limits export to clients that can show those messages; the
cost is accepted. Rejected alternative: accepting a key once most rows decode to readable text,
which can silently produce a wrong archive.

### Validation and Replacement Use One Snapshot

Recovery and decoding each freeze a standalone private copy and read those exact bytes. A source
change, new journal activity, an invalid or duplicate message identity or incomplete decoding
blocks promotion, and atomic replacement keeps the previous archive until the new one has passed.
A cleanup failure after replacement returns a distinct committed receipt, so the caller knows the
new file already exists. Rejected alternative: reading the live database at each stage, where the
validated bytes and the exported bytes can differ.

### The Archive Lives Only in a Private Versioned Companion

Pulled databases, recovery bundles and exports contain private chat data, including the known
plaintext. Every writer resolves its destination inside the `data/` directory of a separately
cloned PRIVATE companion before touching the device, and stops when none is configured. The
companion gives the archive history and diffs; the missing fallback means a real export can never
be committed next to the code. Rejected alternative: a default output directory inside the tool
checkout, which turns one misplaced `git add` into a published chat history.

### Observe, Do Not Modify

Key recovery attaches Frida to the client that is already running and reads messages the client
has already decoded in its Java heap. Nothing on the device is patched, and the only device write
is a uniquely named staging copy that the pull removes. A missing Java bridge or an incomplete heap
scan is a failure, not a partial result. Rejected alternative: spawning or patching the client to
dump the key directly, which changes the account's software and breaks across client builds.

### The Evidence Is a Local Observation, Not a Proof

The recovery bundle records what this machine observed; it is unsigned and cannot authenticate
itself against someone who can edit both the database and the bundle. Reports therefore state the
owner-verification status and decoding coverage separately and never claim whole-account
completeness or compatibility with untested devices. Rejected alternative: presenting a verified
export as proof of a complete account history.
