/**
 * poll.js
 * Handles poll UI state and communicates with the Cloudflare Worker.
 * Falls back gracefully if the Worker is not yet deployed.
 *
 * Worker endpoints:
 *   GET  /api/poll?id={pollId}        → { pollId, results: { [choice]: count } }
 *   POST /api/poll                    → { pollId, choice }  → { ok: true }
 */

const VOTED_KEY = 'arc_voted'; // localStorage key for tracking votes (non-sensitive)

// ── Init ──────────────────────────────────────────
export function initPolls(manifest, scope = document) {
  scope.querySelectorAll('.poll-block').forEach(block => {
    const pollId = block.dataset.pollId;
    if (!pollId) return;

    if (hasVoted(pollId)) {
      showResults(block, pollId);
    } else {
      attachVoteHandlers(block, pollId);
    }
  });
}

// ── Vote submission ───────────────────────────────
function attachVoteHandlers(block, pollId) {
  block.querySelectorAll('.poll-choice-btn').forEach(btn => {
    btn.addEventListener('click', () => handleVote(block, pollId, btn.dataset.choice));
  });
}

async function handleVote(block, pollId, choice) {
  // Optimistically mark as voted
  markVoted(pollId, choice);

  // Update button state immediately
  block.querySelectorAll('.poll-choice-btn').forEach(btn => {
    btn.disabled = true;
    btn.classList.toggle('selected', btn.dataset.choice === choice);
  });

  try {
    const res = await fetch('/api/poll', {
      method:  'POST',
      headers: { 'Content-Type': 'application/json' },
      body:    JSON.stringify({ pollId, choice }),
    });

    if (!res.ok) throw new Error(`poll submit failed: ${res.status}`);
    await showResults(block, pollId);

  } catch (err) {
    // Worker not deployed yet — show graceful fallback
    console.warn('[poll] Worker unavailable, showing local thanks:', err);
    showLocalThanks(block, choice);
  }
}

// ── Results display ───────────────────────────────
async function showResults(block, pollId) {
  try {
    const res = await fetch(`/api/poll?id=${encodeURIComponent(pollId)}`);
    if (!res.ok) throw new Error('results fetch failed');

    const data = await res.json();
    renderResults(block, data.results);

  } catch (err) {
    // Worker not deployed — show local thanks
    const voted = getVotedChoice(pollId);
    showLocalThanks(block, voted);
  }
}

function renderResults(block, results) {
  const choices = block.querySelectorAll('.poll-choice-btn');
  const total   = Object.values(results).reduce((a, b) => a + b, 0) || 1;
  const feedback = block.querySelector('.poll-feedback');

  // Replace buttons with result bars
  const choicesList = block.querySelector('.poll-choices');
  if (!choicesList) return;

  choicesList.innerHTML = Object.entries(results).map(([choice, count]) => {
    const pct = Math.round((count / total) * 100);
    return `
      <li class="poll-result-item">
        <div class="poll-result-label">
          <span>${escHtml(choice)}</span>
          <span class="poll-result-pct">${pct}%</span>
        </div>
        <div class="poll-result-bar-track" role="progressbar" aria-valuenow="${pct}" aria-valuemin="0" aria-valuemax="100" aria-label="${escHtml(choice)}: ${pct}%">
          <div class="poll-result-bar-fill" style="width: ${pct}%"></div>
        </div>
      </li>`;
  }).join('');

  if (feedback) {
    feedback.innerHTML = `<p class="poll-thanks">Response recorded. ${total} reader${total !== 1 ? 's' : ''} have weighed in.</p>`;
  }
}

// Fallback when Worker is not yet live
function showLocalThanks(block, choice) {
  const choicesList = block.querySelector('.poll-choices');
  const feedback    = block.querySelector('.poll-feedback');

  if (choicesList) choicesList.innerHTML = '';
  if (feedback) {
    feedback.innerHTML = `
      <p class="poll-thanks">
        Noted: <em>${escHtml(choice || 'your response')}</em>.
        Results will appear once more readers weigh in.
      </p>`;
  }
}

// ── Vote persistence (localStorage — non-sensitive) ──
function hasVoted(pollId) {
  try {
    const voted = JSON.parse(localStorage.getItem(VOTED_KEY) || '{}');
    return pollId in voted;
  } catch { return false; }
}

function markVoted(pollId, choice) {
  try {
    const voted = JSON.parse(localStorage.getItem(VOTED_KEY) || '{}');
    voted[pollId] = choice;
    localStorage.setItem(VOTED_KEY, JSON.stringify(voted));
  } catch { /* storage unavailable */ }
}

function getVotedChoice(pollId) {
  try {
    const voted = JSON.parse(localStorage.getItem(VOTED_KEY) || '{}');
    return voted[pollId] || null;
  } catch { return null; }
}

function escHtml(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}
