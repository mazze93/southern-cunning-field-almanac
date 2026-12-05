# Chapter Four: The South Branch

Three drafts sit here side by side. None of them is canon yet; which one becomes Chapter Four is the author's call.

| File | Received | Words | Notes |
|---|---|---|---|
| `ch04_draft-v1.0.0.md` | 2026-11-28 | 2,703 | The longest draft. |
| `ch04_draft-v1.1.0.md` | 2026-11-28 | 2,213 | Adds footnotes `[^1]` and `[^2]`. |
| `ch04_revised_received-2026-11-29.md` | 2026-11-29 01:02 UTC | 2,517 | Keeps the provenance header it was saved with. Footnote `[^2]` is defined but no longer referenced. |

Each file is a byte-for-byte copy of its source; `../../manifest.json` holds the SHA-256 of each.

## Comparing them

```zsh
git diff --no-index --word-diff=color ch04_draft-v1.1.0.md ch04_revised_received-2026-11-29.md
```

## When one is chosen

Leave all three files where they are. Record the choice in `manifest.json` (set `canon` on the chosen variant and `compile: true`), and commit with a message that says which draft won and why. The others stay as the record of the road not taken.
