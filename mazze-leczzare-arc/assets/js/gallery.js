/**
 * gallery.js
 * Renders the art gallery grid from gallery.json
 * and manages the lightbox overlay.
 */

// ── Init ──────────────────────────────────────────
export async function initGallery(manifest) {
  const container = document.getElementById('gallery-content');
  if (!container || container.dataset.loaded) return;

  container.innerHTML = `<div class="loading-state">Loading…</div>`;

  try {
    const res = await fetch('/content/art/gallery.json');
    if (!res.ok) throw new Error('gallery.json not found');
    const data = await res.json();

    container.innerHTML = renderGrid(data.assets || []);
    container.dataset.loaded = 'true';
    attachHandlers(data.assets || []);

  } catch (err) {
    container.innerHTML = `<div class="error-state">Gallery coming soon.</div>`;
  }
}

// ── Grid renderer ─────────────────────────────────
function renderGrid(assets) {
  if (!assets.length) {
    return `<p class="error-state" style="margin-top:var(--space-md);">No art assets uploaded yet.</p>`;
  }

  const items = assets.map((asset, i) => `
    <button
      class="gallery-item"
      data-index="${i}"
      aria-label="View: ${escHtml(asset.caption || asset.title)}"
      tabindex="0"
    >
      <img
        src="${escAttr(asset.src)}"
        alt="${escAttr(asset.alt || asset.caption || '')}"
        loading="lazy"
      >
      <div class="gallery-item-caption">${escHtml(asset.title || '')}</div>
    </button>
  `).join('');

  return `
    <div class="gallery-grid">${items}</div>
    <div id="lightbox" class="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer">
      <div class="lightbox-inner">
        <button class="lightbox-close" id="lightbox-close" aria-label="Close image viewer">Close ✕</button>
        <img id="lightbox-img" src="" alt="">
        <p class="lightbox-caption" id="lightbox-caption"></p>
      </div>
    </div>
  `;
}

// ── Event handlers ────────────────────────────────
function attachHandlers(assets) {
  // Open lightbox on item click
  document.querySelectorAll('.gallery-item').forEach(item => {
    item.addEventListener('click', () => {
      const index = parseInt(item.dataset.index, 10);
      openLightbox(assets[index]);
    });
  });

  // Close button
  document.getElementById('lightbox-close')?.addEventListener('click', closeLightbox);

  // Close on backdrop click
  document.getElementById('lightbox')?.addEventListener('click', e => {
    if (e.target.id === 'lightbox') closeLightbox();
  });

  // Close on Escape
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') closeLightbox();
  });
}

function openLightbox(asset) {
  const lightbox = document.getElementById('lightbox');
  const img      = document.getElementById('lightbox-img');
  const caption  = document.getElementById('lightbox-caption');

  if (!lightbox || !img) return;

  img.src      = asset.src;
  img.alt      = asset.alt || asset.caption || '';
  if (caption) caption.textContent = asset.caption || '';

  lightbox.classList.add('open');
  document.getElementById('lightbox-close')?.focus();
}

function closeLightbox() {
  document.getElementById('lightbox')?.classList.remove('open');
}

// ── Utils ─────────────────────────────────────────
function escHtml(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

function escAttr(str) {
  return String(str ?? '')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}
