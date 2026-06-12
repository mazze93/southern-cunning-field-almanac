# docs/system

Repo-ready Southern Cunning internal codex.

## Purpose
This folder is the durable handoff and system-memory layer for gosouth. It packages the human handoff, LLM handoff, implementation spec, palette analysis, and codex index in one relative-link bundle.

## Theme system
The shared CSS now supports multiple accents and future expansion without replacing the shell:
- `data-theme="embers"` — default bronze/gold emphasis.
- `data-theme="haint"` — haint-blue-forward variant.
- `data-theme="marsh"` — muted green/swamp variant.

The shell also includes the following accent token:

```css
:root {
  --color-haint-blue: #C5DBDC;
  --color-haint-blue-rgb: 197 219 220;
  --color-haint-blue-hsl: 183 24% 82%;
}
```

## Files
- `index.html` — codex entry point.
- `gosouth-handoff-context.html` — human-readable briefing.
- `gosouth-llm-handoff.html` — model/collaborator handoff.
- `gosouth-implementation-spec.html` — execution-facing spec.
- `consistency-review.md` — final QA/context-signal review.
- `codex-palette-analysis.json` — palette/reference analysis.
- `bundle-manifest.json` — portable bundle manifest.
- `assets/bundle.css` — shared shell and theme system.
- `assets/thumbs/` — embedded reference thumbnails.
- 'space-ops.html' — Space operations codex (query patterns, engines, ethics).
- 'space-ops.md' — raw notes backing the Space Ops codex.
