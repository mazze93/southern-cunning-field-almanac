# mazze-leczzare-arc

Early Reader (ARC) platform for *Go South for Cunning* and *Southern Cunning Field Almanac*.
Hosted at `arc.mazzleczzare.com` via Cloudflare Pages.

## Stack

- Vanilla HTML/CSS/JS — no build step, no framework
- Cloudflare Pages — static hosting, git-deploy
- Cloudflare Workers + KV — poll API (deploy separately)
- Content as JSON — add chapters without touching the shell

---

## First deploy

```bash
# 1. Create repo and push
git init
git remote add origin https://github.com/mazze-leczzare/mazze-leczzare-arc
git add .
git commit -m "init: arc reader shell"
git push -u origin main

# 2. In Cloudflare dashboard:
#    Pages → Create project → Connect to Git → select mazze-leczzare-arc
#    Build command: (leave blank — no build step)
#    Output directory: /
#    Deploy

# 3. Add custom domain in Pages settings:
#    Custom domains → arc.mazzleczzare.com
#    Cloudflare adds the CNAME automatically if the domain is on the same account
```

## Poll Worker setup (Phase 2)

```bash
# Install wrangler if you don't have it
npm install -g wrangler

# Create KV namespace
wrangler kv:namespace create ARC_POLLS
# → Copy the id it gives you into wrangler.toml

# Deploy the worker
wrangler deploy workers/poll-worker.js
```

---

## Adding a chapter

1. Create `content/chapters/ch02-[slug].json` (copy ch01 as template)
2. Add one entry to `content/manifest.json` under `"chapters"`
3. `git push` — live in ~30 seconds

Chapter JSON structure:
```json
{
  "id": "ch02-yourslug",
  "title": "Chapter Title",
  "subtitle": "Optional subtitle",
  "sectionLabel": "Chapter Two",
  "number": 2,
  "status": "arc-draft",
  "blocks": [
    { "type": "field-note", "ref": "FN-2.1" },
    { "type": "prose", "content": "Your prose here.\n\nDouble newline = new paragraph." },
    { "type": "poll", "id": "ch02-[question-slug]", "question": "?", "choices": ["A","B","C"] }
  ]
}
```

Block types:
| type | what it does |
|---|---|
| `prose` | Narrative text. Double `\n\n` = paragraph break. `<em>` and `<strong>` pass through. First block gets drop cap. |
| `field-note` | Pulls from `content/almanac/field-notes.json` by `ref` ID |
| `poll` | Reader feedback widget. Needs Worker deployed for results. Works locally as local-thanks fallback. |
| `display` | Centered display line (used for the Almanac title reveal) |
| `asterism` | `⁂` break |

---

## Adding a Field Note

Add to `content/almanac/field-notes.json`:

```json
{
  "id": "FN-2.1",
  "number": "2.1",
  "title": "Entry Title",
  "symbol": "What it looks like when it's watching.",
  "mechanic": "What it does.",
  "cost": "What it costs.",
  "warning": "What not to say out loud.",
  "source": "TCF Almanac, wherever you found it"
}
```

Valid field keys (all optional except `id`, `number`, `title`):
`symbol` · `relic` · `ritual` · `mechanic` · `behavior` · `threshold` ·
`exchange` · `protection` · `cost` · `warning` · `observation` · `constraint`

---

## Adding art

1. Drop image into `content/art/images/`
2. Add entry to `content/art/gallery.json`:

```json
{
  "id": "unique-id",
  "title": "Display title",
  "caption": "Caption shown in lightbox",
  "alt": "Descriptive alt text for screen readers",
  "src": "/content/art/images/your-file.jpg",
  "category": "cover | illustration | map | relic"
}
```

---

## Design system

CSS tokens live in `assets/css/tokens.css`.
Do not add new font families or color tokens — extend by composing existing values.

Fonts: Cinzel Decorative · Cinzel · IM Fell English · Spectral
Palette: see `tokens.css`
