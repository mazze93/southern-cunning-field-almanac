/**
 * renderer.js
 * Turns chapter JSON + field-notes index into HTML strings.
 * Pure functions — no DOM side-effects.
 * Exported for use by reader.js; also exposed on window.__renderer
 * so the almanac detail overlay can call renderFieldNote directly.
 */

// ── Chapter renderer ──────────────────────────────
export function renderChapter(chapter, fieldNotes) {
  const noteMap = buildNoteMap(fieldNotes?.notes || []);

  const heading = chapter.id === 'invocation'
    ? `<h1 class="invocation-title">${chapter.title}</h1>`
    : `
      <h2 class="chapter-title">${chapter.title}</h2>
      ${chapter.subtitle ? `<h3 class="chapter-sub">${chapter.subtitle}</h3>` : ''}
    `;

  const blocks = (chapter.blocks || []).map((block, i) =>
    renderBlock(block, noteMap, i)
  ).join('\n');

  const wrapClass = chapter.id === 'invocation'
    ? 'invocation'
    : '';

  return `
    <article class="${wrapClass}" aria-label="${chapter.title}">
      <p class="section-label">${chapter.sectionLabel || (chapter.number ? `Chapter ${chapter.number}` : '')}</p>
      ${heading}
      ${blocks}
      <div class="asterism" aria-hidden="true">⁂</div>
    </article>
  `;
}

// ── Block dispatcher ──────────────────────────────
function renderBlock(block, noteMap, index) {
  switch (block.type) {
    case 'prose':       return renderProse(block, index);
    case 'field-note':  return renderFieldNoteBlock(block, noteMap);
    case 'poll':        return renderPollBlock(block);
    case 'asterism':    return `<div class="asterism" aria-hidden="true">⁂</div>`;
    case 'display':     return `<p class="display-line">${escHtml(block.content)}</p>`;
    default:
      console.warn('[renderer] unknown block type:', block.type);
      return '';
  }
}

// ── Prose block ───────────────────────────────────
function renderProse(block, index) {
  // Split on double newline to get paragraphs
  const paragraphs = block.content
    .split(/\n\n+/)
    .map(p => p.trim())
    .filter(Boolean)
    .map((p, i) => {
      // Preserve <em> and <strong> passthrough (author-controlled markup)
      // Everything else is escaped to prevent XSS
      const safe = sanitizeInline(p);
      return `<p>${safe}</p>`;
    })
    .join('\n');

  // First prose block in chapter gets drop cap
  const cls = index === 0 ? 'prose with-dropcap' : 'prose';
  return `<div class="${cls}">${paragraphs}</div>`;
}

// ── Field note block (inline in chapter) ──────────
function renderFieldNoteBlock(block, noteMap) {
  const note = noteMap[block.ref];
  if (!note) {
    return `<div class="error-state">Field Note ${block.ref} not found.</div>`;
  }
  return renderFieldNote(note);
}

// ── Field note renderer (also used by almanac detail) ─
export function renderFieldNote(note) {
  const fields = buildFieldRows(note);

  return `
    <div class="field-note" role="note" aria-label="Field Note ${note.number} — ${note.title}">
      <span class="fn-label">The Southern Cunning Field Almanac</span>
      <span class="fn-title">Field Note ${note.number} — ${note.title}</span>
      <div class="fn-body">
        ${fields}
      </div>
      ${note.source ? `<p class="fn-source">— <em>${escHtml(note.source)}</em></p>` : ''}
    </div>
  `;
}

// Build <p> rows from note fields in canonical display order
function buildFieldRows(note) {
  const ORDER = ['symbol', 'relic', 'ritual', 'mechanic', 'behavior',
                 'threshold', 'exchange', 'protection', 'cost', 'warning',
                 'observation', 'constraint'];
  const LABELS = {
    symbol:      'Symbol',
    relic:       'Relic',
    ritual:      'Ritual',
    mechanic:    'Mechanic',
    behavior:    'Behavior',
    threshold:   'Threshold',
    exchange:    'Exchange',
    protection:  'Protection',
    cost:        'Cost',
    warning:     'Warning',
    observation: 'Observation',
    constraint:  'Constraint',
  };

  return ORDER
    .filter(key => note[key] != null)
    .map(key => `
      <p>
        <strong>${LABELS[key]}:</strong>
        ${sanitizeInline(note[key])}
      </p>`)
    .join('\n');
}

// ── Poll placeholder block ────────────────────────
// Actual poll logic is in poll.js; this renders the shell.
function renderPollBlock(block) {
  const choicesHtml = (block.choices || []).map((choice, i) => `
    <li>
      <button
        class="poll-choice-btn"
        data-poll-id="${escAttr(block.id)}"
        data-choice="${escAttr(choice)}"
        aria-label="${escAttr(choice)}"
      >${escHtml(choice)}</button>
    </li>
  `).join('');

  return `
    <div
      class="poll-block"
      data-poll-id="${escAttr(block.id)}"
      role="group"
      aria-labelledby="poll-q-${escAttr(block.id)}"
    >
      <span class="poll-label">Reader Notes</span>
      <span class="poll-question" id="poll-q-${escAttr(block.id)}">
        ${escHtml(block.question)}
      </span>
      <ul class="poll-choices" role="list">
        ${choicesHtml}
      </ul>
      <div class="poll-feedback" aria-live="polite"></div>
    </div>
  `;
}

// ── Utilities ─────────────────────────────────────
function buildNoteMap(notes) {
  return Object.fromEntries(notes.map(n => [n.id, n]));
}

// Allow only <em> and <strong> in author content — everything else escaped
function sanitizeInline(str) {
  if (!str) return '';
  return String(str)
    .replace(/&/g,  '&amp;')
    .replace(/</g,  '&lt;')
    .replace(/>/g,  '&gt;')
    .replace(/&lt;em&gt;(.*?)&lt;\/em&gt;/g, '<em>$1</em>')
    .replace(/&lt;strong&gt;(.*?)&lt;\/strong&gt;/g, '<strong>$1</strong>');
}

function escHtml(str) {
  return String(str ?? '')
    .replace(/&/g,  '&amp;')
    .replace(/</g,  '&lt;')
    .replace(/>/g,  '&gt;')
    .replace(/"/g,  '&quot;');
}

function escAttr(str) {
  return String(str ?? '').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

// Expose for almanac detail overlay
window.__renderer = { renderFieldNote };
