# canon/

The working canon for *Go South for Cunning*, *The Southern Cunning Field Almanac* and *How to Steal the Moon*.

| Folder | What it is |
|---|---|
| `v0.1.0/` | Mazze's July 2026 canon starter, byte-identical to the package received 2026-11-28 (`sha256sum -c SHA256SUMS.txt` passes). Never edited. |
| `v0.2.0/` | The same canon with every claim re-sourced against the files found by 2026-11-28. Start with `CHANGELOG_v0.2.0.md`. |
| `v0.2.1/` | v0.2.0 plus the Invocation–Chapter Three drafts from the older Claude project. Read `CHANGELOG_v0.2.1.md` for the delta. |
| `v0.2.2/` | v0.2.1 with the Stratigraphic Crossroads kept as a live instrument and its fit with §5 recorded as an open mapping. Read `CHANGELOG_v0.2.2.md`. |
| `v0.2.3/` | v0.2.2 with the story engine's authored April source added. **Current version.** Read `CHANGELOG_v0.2.3.md`. |
| `tools/validate_state.py` | Checks a `PROJECT_STATE` file against `v0.1.0/schemas/source-claim.schema.json`, plus unique ids and resolvable `conflicts_with`. |

Statuses follow v0.1.0 §1 (verified, reported, provisional, superseded, open). A new version goes in a new folder; earlier folders are kept as they are.

```zsh
python3 -I canon/tools/validate_state.py canon/v0.2.0/PROJECT_STATE_v0.2.0.json
```
