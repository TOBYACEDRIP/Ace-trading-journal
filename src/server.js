// Hosted mode: one HTTP server with the dashboard AND a remote MCP endpoint, for running on a host such as Fly.io
// so the journal is reachable from a device that can't run the stdio server (e.g. an iPad).
//
//   JOURNAL_TOKEN   required, >= 16 chars. The only secret:
//                     MCP:       Authorization: Bearer <token>   or   https://host/mcp/<token>  (for clients with no header field)
//                     Dashboard: HTTP Basic auth, any username, password = token
//   PORT            default 8080 (JOURNAL_PORT also accepted)
//   JOURNAL_DATA_DIR  put this on a persistent volume
import { Hono } from 'hono';
import { serve } from '@hono/node-server';
import { createHash, timingSafeEqual } from 'node:crypto';
import { WebStandardStreamableHTTPServerTransport } from '@modelcontextprotocol/sdk/server/webStandardStreamableHttp.js';
import { openDb } from './db.js';
import { createServer } from './mcp.js';
import { buildApp } from './web.js';

const digest = (s) => createHash('sha256').update(String(s)).digest();
const safeEqual = (a, b) => timingSafeEqual(digest(a), digest(b));

export function buildHostedApp(db, token) {
  if (!token || token.length < 16) throw new Error('JOURNAL_TOKEN must be set to a secret of at least 16 characters');

  // Failed-auth throttle per client IP: 10 failures per minute, then 429 until the window passes.
  const fails = new Map();
  const clientId = (c) => c.req.header('fly-client-ip') || c.req.header('x-forwarded-for')?.split(',')[0].trim() || 'local';
  const blocked = (c) => { const f = fails.get(clientId(c)); return f && f.reset > Date.now() && f.n >= 10; };
  const recordFail = (c) => {
    const id = clientId(c), now = Date.now(), f = fails.get(id);
    if (!f || f.reset <= now) fails.set(id, { n: 1, reset: now + 60_000 }); else f.n++;
    if (fails.size > 1000) for (const [k, v] of fails) if (v.reset <= now) fails.delete(k);
  };
  const deny = (c, status, headers = {}) => { recordFail(c); return c.body(status === 401 ? 'unauthorized' : 'too many attempts', status, headers); };

  const app = new Hono();
  app.get('/healthz', (c) => c.text('ok'));

  // ---- remote MCP (stateless: a fresh server per request over the shared database)
  app.all('/mcp/:token?', async (c) => {
    if (blocked(c)) return c.body('too many attempts', 429);
    const bearer = (c.req.header('authorization') || '').replace(/^Bearer\s+/i, '');
    if (!safeEqual(c.req.param('token') ?? bearer, token)) return deny(c, 401, { 'WWW-Authenticate': 'Bearer' });
    const server = createServer(db, { hosted: true });
    const transport = new WebStandardStreamableHTTPServerTransport({ sessionIdGenerator: undefined, enableJsonResponse: true });
    try {
      await server.connect(transport);
      return await transport.handleRequest(c.req.raw);
    } finally {
      await server.close().catch(() => {});
    }
  });

  // ---- dashboard behind Basic auth
  app.use('*', async (c, next) => {
    if (blocked(c)) return c.body('too many attempts', 429);
    const m = /^Basic\s+(.+)$/i.exec(c.req.header('authorization') || '');
    const pass = m ? Buffer.from(m[1], 'base64').toString('utf8').replace(/^[^:]*:/, '') : '';
    if (!m || !safeEqual(pass, token)) return deny(c, 401, { 'WWW-Authenticate': 'Basic realm="Trading journal", charset="UTF-8"' });
    await next();
  });
  app.route('/', buildApp(db));
  return app;
}

export async function startHosted({ port = Number(process.env.PORT || process.env.JOURNAL_PORT || 8080), token = process.env.JOURNAL_TOKEN } = {}) {
  const app = buildHostedApp(openDb(), token);
  return new Promise((resolve) => {
    const srv = serve({ fetch: app.fetch, port, hostname: '0.0.0.0' }, (info) => resolve({ server: srv, port: info.port }));
  });
}
