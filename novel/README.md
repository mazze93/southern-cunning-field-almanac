# Go South for Cunning: manuscript

The novel's chapters as plain Markdown, one file per chapter, under version control. A Scrivener project is built from these files whenever you want one.

**The Markdown files are the record.** The Scrivener project is a working copy you can rebuild at any time.

## Layout

```
novel/
├── README.md                 this file
├── manifest.json             reading order, status, source and SHA-256 for every chapter
├── .gitattributes            word-level diffs for prose
├── .gitignore                keeps generated Scrivener output out of git
├── chapters/
│   ├── 00-invocation.md
│   ├── 01-the-waystation.md
│   ├── 02-the-accommodation.md
│   ├── 03-the-coterie.md
│   └── 04-the-south-branch/  three drafts side by side, none chosen (see its README)
└── tools/
    └── build_scrivener.py    builds the .scriv project and an RTF import folder
```

Chapter Five has a slot in the manifest and an empty document in the Scrivener binder. It has no file yet.

**Held back for now:** Chapters Two, Three and the three Chapter Four drafts are listed in the manifest but not yet committed here, because this repository is public and those chapters are unreleased. Until they land, `build_scrivener.py` gives them empty binder documents and says so.

## Conventions

- **One paragraph per line.** Git compares lines, so a paragraph that is one line shows up as one change. Don't hard-wrap.
- **Field notes** are blockquotes: a bold `Field Note N.N — Title` line, one `Label: value` line each, and the `— source` line last.
- **Scene breaks** are `---` on their own line. `⁂` is kept wherever the source used it.
- **Display lines** (the large set-off lines in the ARC reader) sit under an `<!-- display -->` marker, which is invisible when rendered.
- **Footnotes** use `[^1]` in the text and `[^1]: …` at the end of the chapter.
- **Spellings are kept exactly as each source has them.** Don't normalize names across chapters.
- Chapter files carry no front matter, so Scrivener and other tools import pure prose. Metadata lives in `manifest.json`.

## Working with git as an author

- **Branch per revision pass:** `git switch -c revise/ch02-pass-2`. Merge when the pass is done.
- **Commit per sitting or per scene,** with a message that says what changed in story terms: "Ch2: Devil arrives earlier; cut the bottle line".
- **Read changes by word, not by line:**
  ```zsh
  git diff --word-diff=color -- novel/chapters/02-the-accommodation.md
  git log -p --word-diff=color -- novel/chapters/02-the-accommodation.md
  ```
- **Tag milestones** so you can always get back to them: `git tag -a ch04-canon-chosen -m "Chapter Four: chose …"`.
- **Never overwrite a draft to "replace" it.** A new version is a commit. Alternate drafts that both matter sit side by side, as Chapter Four does now.
- **Word counts:** `manifest.json` records them at import. Recount any chapter with `wc -w novel/chapters/*.md`.

## Scrivener

### Build the project

```zsh
python3 novel/tools/build_scrivener.py
open "novel/build/Go South for Cunning.scriv"
```

This writes, under `novel/build/` (ignored by git):

- `Go South for Cunning.scriv`: a Scrivener 3 project.
- `Go South for Cunning.scriv.zip`: the same, zipped.
- `rtf-import/`: one numbered RTF per chapter.

The binder looks like this:

```
Manuscript
├── Invocation
├── Chapter One: The Waystation
├── Chapter Two: The Accommodation
├── Chapter Three: The Coterie
├── Chapter Four: The South Branch (three drafts, none chosen)   not in compile
│   ├── Ch4 draft v1.0.0
│   ├── Ch4 draft v1.1.0
│   └── Ch4 revised (received 2026-11-29)
└── Chapter Five                                               empty, not in compile
Research
└── Provenance (generated from manifest.json)
Trash
```

Each Chapter Four draft carries its provenance in the binder synopsis. Field notes come through indented and bold-titled, italics come through as italics, and `---` becomes a centered `* * *`.

### Untested

The generator has not been opened in Scrivener yet. The binder XML parses and every RTF file is balanced and opens in LibreOffice with the text intact, but Scrivener itself may refuse or repair the package. If it does:

1. Make a new blank Scrivener project.
2. **File › Import › Files…** and pick everything in `rtf-import/`. The numbers keep the reading order.
3. Drag the three Chapter Four drafts into a folder and untick **Include in Compile** on it.

### Bringing Scrivener edits back to git

Scrivener doesn't write to these files. To commit work done in Scrivener:

1. **File › Sync › with External Folder…**, format **Plain Text**, file extension `.md`, sync the Draft folder only.
2. Copy the changed chapter text into its file in `novel/chapters/`, keeping one paragraph per line.
3. Review with `git diff --word-diff`, then commit.

Rebuild the Scrivener project from git after a merge, rather than editing both sides at once.

## Provenance

Every chapter's source, conversion and SHA-256 are in `manifest.json`. In short:

| Chapter | Source | How it got here |
|---|---|---|
| Invocation | ARC reader JSON in this repo | Converted; text unchanged |
| One | ARC reader JSON + field-notes JSON in this repo | Converted; field notes composed into the chapter; reader polls left out |
| Two | PDF draft, 2026-04-18 | Rebuilt from the PDF layout; checked word for word against its text |
| Three | Markdown draft, 2026-04-19 | Byte-for-byte copy |
| Four | Three Markdown drafts, 2026-11-28 and 2026-11-29 | Byte-for-byte copies |
