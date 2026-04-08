/**
 * poll-worker.js
 * Cloudflare Worker — handles poll vote submission and result retrieval.
 * Deploy via: wrangler deploy workers/poll-worker.js
 *
 * KV namespace: ARC_POLLS (bind in wrangler.toml)
 * Rate limit: 1 vote per IP per poll (stored in KV with 24h TTL)
 *
 * Endpoints:
 *   GET  /api/poll?id={pollId}     → { pollId, results, total }
 *   POST /api/poll                 → body: { pollId, choice } → { ok: true }
 */

const CORS_ORIGIN  = 'https://arc.mazzleczzare.com';
const RATE_TTL_SEC = 86400; // 24 hours between votes per IP per poll

export default {
  async fetch(request, env) {
    const url    = new URL(request.url);
    const method = request.method.toUpperCase();

    // CORS preflight
    if (method === 'OPTIONS') {
      return corsResponse(null, 204);
    }

    // Route
    if (url.pathname === '/api/poll') {
      if (method === 'GET')  return handleGet(request, env, url);
      if (method === 'POST') return handlePost(request, env);
    }

    return new Response('Not found', { status: 404 });
  }
};

// ── GET /api/poll?id={pollId} ─────────────────────
async function handleGet(request, env, url) {
  const pollId = url.searchParams.get('id');
  if (!pollId) return jsonResponse({ error: 'id required' }, 400);

  try {
    const results = await getResults(env.ARC_POLLS, pollId);
    const total   = Object.values(results).reduce((a, b) => a + b, 0);
    return jsonResponse({ pollId, results, total });
  } catch (err) {
    return jsonResponse({ error: 'failed to fetch results' }, 500);
  }
}

// ── POST /api/poll ────────────────────────────────
async function handlePost(request, env) {
  let body;
  try {
    body = await request.json();
  } catch {
    return jsonResponse({ error: 'invalid JSON' }, 400);
  }

  const { pollId, choice } = body;
  if (!pollId || !choice) {
    return jsonResponse({ error: 'pollId and choice required' }, 400);
  }

  // Sanitize inputs
  const safePollId = String(pollId).slice(0, 64).replace(/[^a-zA-Z0-9_-]/g, '');
  const safeChoice = String(choice).slice(0, 256);

  if (!safePollId) return jsonResponse({ error: 'invalid pollId' }, 400);

  // Rate limit by IP + poll
  const ip      = request.headers.get('CF-Connecting-IP') || 'unknown';
  const rateKey = `ratelimit:${safePollId}:${ip}`;

  const alreadyVoted = await env.ARC_POLLS.get(rateKey);
  if (alreadyVoted) {
    return jsonResponse({ error: 'already voted', alreadyVoted: true }, 429);
  }

  try {
    // Increment vote count
    const countKey = `poll:${safePollId}:${safeChoice}`;
    const current  = parseInt(await env.ARC_POLLS.get(countKey) || '0', 10);
    await env.ARC_POLLS.put(countKey, String(current + 1));

    // Set rate limit record
    await env.ARC_POLLS.put(rateKey, '1', { expirationTtl: RATE_TTL_SEC });

    return jsonResponse({ ok: true });

  } catch (err) {
    return jsonResponse({ error: 'vote storage failed' }, 500);
  }
}

// ── Helpers ───────────────────────────────────────

// Fetch all choices for a poll and return { [choice]: count }
async function getResults(kv, pollId) {
  const safePollId = String(pollId).slice(0, 64).replace(/[^a-zA-Z0-9_-]/g, '');
  const prefix     = `poll:${safePollId}:`;
  const list       = await kv.list({ prefix });

  const results = {};
  await Promise.all(
    list.keys.map(async ({ name }) => {
      const choice = name.replace(prefix, '');
      const count  = parseInt(await kv.get(name) || '0', 10);
      results[choice] = count;
    })
  );
  return results;
}

function jsonResponse(data, status = 200) {
  return corsResponse(JSON.stringify(data), status, 'application/json');
}

function corsResponse(body, status = 200, contentType = 'text/plain') {
  return new Response(body, {
    status,
    headers: {
      'Content-Type':                contentType,
      'Access-Control-Allow-Origin': CORS_ORIGIN,
      'Access-Control-Allow-Methods':'GET, POST, OPTIONS',
      'Access-Control-Allow-Headers':'Content-Type',
    },
  });
}
