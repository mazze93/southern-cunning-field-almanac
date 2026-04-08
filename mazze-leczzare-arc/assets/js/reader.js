/**
 * reader.js
 * Shell router — manages section visibility, chapter subnav,
 * and coordinates renderer + gallery + poll modules.
 */

import { renderChapter } from './renderer.js';
import { initGallery }   from './gallery.js';
import { initPolls }     from './poll.js';

// ── State ─────────────────────────────────────────
let manifest       = null;
let activeSection  = 'cover';
let activeChapter  = null;

// ── Boot ──────────────────────────────────────────
document.addEventListener('DOMContentLoaded', async () => {
  manifest = await loadManifest();
  buildChapterSubnav();
  handleHashNav();
  window.addEventListener('hashchange', handleHashNav);
  document.getElementById('save-pdf-btn')?.addEventListener('click', () => window.print());
});

// ── Manifest ──────────────────────────────────────
async function loadManifest() {
  try {
    const res = await fetch('/content/manifest.json');
    if (!res.ok) throw new Error(`manifest fetch failed: ${res.status}`);
    return await res.json();
  } catch (err) {
    console.error('[reader] manifest load error:', err);
    return { chapters: [], art: [], polls: [] };
  }
}

// ── Hash-based routing ────────────────────────────
// Routes: #cover | #chapters | #chapters/ch01-waystation | #almanac | #art | #notes
function handleHashNav() {
  const hash    = window.location.hash.replace('#', '') || 'cover';
  const [section, sub] = hash.split('/');

  activateSection(section || 'cover');

  if (section === 'chapters') {
    const chapterId = sub || manifest?.chapters?.[0]?.id;
    if (chapterId) loadChapter(chapterId);
  }
}

// ── Section activation ────────────────────────────
function activateSection(sectionId) {
  activeSection = sectionId;

  // Update nav tabs
  document.querySelectorAll('.nav-tab').forEach(tab => {
    const active = tab.dataset.section === sectionId;
    tab.classList.toggle('active', active);
    tab.setAttribute('aria-selected', active ? 'true' : 'false');
  });

  // Show/hide panels
  document.querySelectorAll('.section-panel').forEach(panel => {
    panel.classList.toggle('active', panel.id === `panel-${sectionId}`);
  });

  // Show/hide chapter subnav
  const chapterNav = document.getElementById('chapter-nav');
  if (chapterNav) {
    chapterNav.classList.toggle('visible', sectionId === 'chapters');
  }

  // Lazy-init sections
  if (sectionId === 'art')     initGallery(manifest);
  if (sectionId === 'notes')   initPolls(manifest);
  if (sectionId === 'almanac') initAlmanac();
}

// ── Chapter loading ───────────────────────────────
async function loadChapter(chapterId) {
  if (activeChapter === chapterId) return;
  activeChapter = chapterId;

  // Update subnav
  document.querySelectorAll('.chapter-nav-item').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.chapter === chapterId);
  });

  const container = document.getElementById('chapter-content');
  if (!container) return;

  container.innerHTML = `<div class="loading-state" aria-live="polite">Loading…</div>`;

  try {
    const [chapterRes, fieldNotesRes] = await Promise.all([
      fetch(`/content/chapters/${chapterId}.json`),
      fetch('/content/almanac/field-notes.json'),
    ]);

    if (!chapterRes.ok) throw new Error(`chapter ${chapterId} not found`);

    const chapter    = await chapterRes.json();
    const fieldNotes = fieldNotesRes.ok ? await fieldNotesRes.json() : { notes: [] };

    container.innerHTML = renderChapter(chapter, fieldNotes);

    // Update page title for a11y / bookmarking
    document.title = `${chapter.title} — Go South for Cunning ARC`;

    // Init any polls embedded in this chapter
    initPolls(manifest, container);

    // Scroll to top of content
    container.scrollIntoView({ behavior: 'smooth', block: 'start' });

  } catch (err) {
    console.error('[reader] chapter load error:', err);
    container.innerHTML = `
      <div class="error-state" role="alert">
        This chapter isn't available yet. Check back soon.
      </div>`;
  }
}

// ── Chapter subnav builder ────────────────────────
function buildChapterSubnav() {
  const nav = document.getElementById('chapter-nav');
  if (!nav || !manifest?.chapters?.length) return;

  nav.innerHTML = manifest.chapters.map(ch => `
    <button
      class="chapter-nav-item"
      data-chapter="${ch.id}"
      aria-label="Go to ${ch.title}"
      onclick="window.location.hash='chapters/${ch.id}'"
    >${ch.navLabel || ch.title}</button>
  `).join('');
}

// ── Almanac init ──────────────────────────────────
async function initAlmanac() {
  const container = document.getElementById('almanac-content');
  if (!container || container.dataset.loaded) return;

  container.innerHTML = `<div class="loading-state">Loading…</div>`;

  try {
    const res = await fetch('/content/almanac/field-notes.json');
    if (!res.ok) throw new Error('field-notes fetch failed');
    const data = await res.json();

    container.innerHTML = buildAlmanacGrid(data.notes);
    container.dataset.loaded = 'true';
    attachAlmanacHandlers(data.notes);

  } catch (err) {
    container.innerHTML = `<div class="error-state">Almanac unavailable.</div>`;
  }
}

function buildAlmanacGrid(notes) {
  if (!notes?.length) return '<p class="error-state">No entries yet.</p>';

  return `<div class="almanac-grid">
    ${notes.map(note => `
      <button
        class="almanac-card"
        data-note-id="${note.id}"
        aria-label="View field note ${note.number}: ${note.title}"
        tabindex="0"
      >
        <span class="almanac-card-number">Field Note ${note.number}</span>
        <span class="almanac-card-title">${note.title}</span>
        <p class="almanac-card-symbol">${note.symbol}</p>
      </button>
    `).join('')}
  </div>
  <div id="almanac-detail" class="almanac-detail" role="dialog" aria-modal="true" aria-label="Field Note detail"></div>`;
}

function attachAlmanacHandlers(notes) {
  document.querySelectorAll('.almanac-card').forEach(card => {
    card.addEventListener('click', () => {
      const note = notes.find(n => n.id === card.dataset.noteId);
      if (note) openAlmanacDetail(note);
    });
  });
}

function openAlmanacDetail(note) {
  const detail = document.getElementById('almanac-detail');
  if (!detail) return;

  const { renderFieldNote } = window.__renderer || {};
  detail.innerHTML = `
    <div class="almanac-detail-inner">
      <button class="almanac-detail-close" onclick="closeAlmanacDetail()" aria-label="Close">Close ✕</button>
      ${renderFieldNote ? renderFieldNote(note) : '<p>Unavailable</p>'}
    </div>`;

  detail.classList.add('open');
  detail.querySelector('.almanac-detail-close')?.focus();

  // Close on Escape or backdrop click
  detail.addEventListener('click', e => { if (e.target === detail) closeAlmanacDetail(); });
  document.addEventListener('keydown', function handler(e) {
    if (e.key === 'Escape') { closeAlmanacDetail(); document.removeEventListener('keydown', handler); }
  });
}

window.closeAlmanacDetail = function() {
  document.getElementById('almanac-detail')?.classList.remove('open');
};

// ── Expose nav helper to inline onclick attrs ─────
window.activateSection = activateSection;
