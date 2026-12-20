// Hosted mode: dashboard behind Basic auth + remote MCP over HTTP, driven the way a remote client would.
import { test, after } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js';

const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'atj-hosted-'));
process.env.JOURNAL_DATA_DIR = tmp;
const TOKEN = 'test-token-0123456789abcdef';
const { startHosted } = await import('../src/server.js');
const { server, port } = await startHosted({ port: 0, token: TOKEN });
const base = `http://127.0.0.1:${port}`;
const basic = (pw) => ({ Authorization: 'Basic ' + Buffer.from(`me:${pw}`).toString('base64') });

const connect = async (url, headers) => {
  const client = new Client({ name: 'test', version: '0' });
  await client.connect(new StreamableHTTPClientTransport(new URL(url), headers ? { requestInit: { headers } } : undefined));
  return client;
};
const clients = [];
after(async () => { for (const c of clients) await c.close(); server.close(); });
const call = async (client, name, args = {}) => {
  const r = await client.callTool({ name, arguments: args });
  if (r.isError) throw new Error(r.content[0].text);
  try { return JSON.parse(r.content[0].text); } catch { return r.content[0].text; }
};

test('refuses to start without a strong token', async () => {
  await assert.rejects(startHosted({ port: 0, token: 'short' }), /JOURNAL_TOKEN/);
});

test('health check is open; dashboard and API need the password', async () => {
  assert.equal((await fetch(`${base}/healthz`)).status, 200);
  const anon = await fetch(`${base}/`);
  assert.equal(anon.status, 401);
  assert.match(anon.headers.get('www-authenticate'), /Basic/);
  assert.equal((await fetch(`${base}/api/meta`, { headers: basic('wrong-password') })).status, 401);
  const ok = await fetch(`${base}/`, { headers: basic(TOKEN) });
  assert.equal(ok.status, 200);
  assert.match(await ok.text(), /<html/i);
  assert.equal((await fetch(`${base}/api/meta`, { headers: basic(TOKEN) })).status, 200);
});

test('risk endpoint without an account is a 400, not a crash', async () => {
  assert.equal((await fetch(`${base}/api/risk`, { headers: basic(TOKEN) })).status, 400);
});

test('MCP endpoint rejects missing and wrong tokens', async () => {
  assert.equal((await fetch(`${base}/mcp`, { method: 'POST' })).status, 401);
  assert.equal((await fetch(`${base}/mcp/not-the-token`, { method: 'POST' })).status, 401);
  assert.equal((await fetch(`${base}/mcp`, { method: 'POST', headers: { Authorization: 'Bearer nope' } })).status, 401);
});

test('hosted MCP: bearer + URL-token auth, hosted tool set, full agent round-trip', async () => {
  const viaHeader = await connect(`${base}/mcp`, { Authorization: `Bearer ${TOKEN}` });
  const viaUrl = await connect(`${base}/mcp/${TOKEN}`);
  clients.push(viaHeader, viaUrl);

  const tools = (await viaHeader.listTools()).tools.map(t => t.name);
  for (const t of ['get_setup_status', 'log_trade', 'get_stats', 'add_screenshot', 'run_sql_readonly']) assert.ok(tools.includes(t), t);
  for (const t of ['start_dashboard', 'stop_dashboard', 'dashboard_status', 'import_statement']) assert.ok(!tools.includes(t), `${t} must not be exposed when hosted`);

  assert.equal((await call(viaHeader, 'get_setup_status')).onboarded, false);
  await call(viaHeader, 'set_profile', { entries: { language: 'English' } });
  await call(viaHeader, 'import_preset', { preset: 'trend-pullback', slug: 'pb' });
  const { session_id } = await call(viaHeader, 'start_session', { symbol: 'EURUSD', mode: 'live', strategy: 'pb', date: '2026-09-23' });
  const { trade_id } = await call(viaUrl, 'log_trade', { session_id, direction: 'buy', entry: 1, sl: 0.9, exit_price: 1.2 });
  assert.equal((await call(viaUrl, 'get_trade', { trade_id })).result_r, 2);
  assert.equal((await call(viaHeader, 'get_setup_status')).onboarded, true);

  // data written over MCP is what the dashboard serves
  const meta = await (await fetch(`${base}/api/meta`, { headers: basic(TOKEN) })).json();
  assert.equal(meta.strategies[0].slug, 'pb');

  // screenshots: base64 works and is served behind auth; server file paths are refused
  const png = Buffer.from('iVBORw0KGgo=', 'base64');
  const shot = await call(viaHeader, 'add_screenshot', { trade_id, image_base64: png.toString('base64'), ext: 'png', caption: 'entry' });
  assert.equal(shot.path, `trade-${trade_id}-1.png`);
  assert.deepEqual(fs.readFileSync(path.join(tmp, 'screenshots', shot.path)), png);
  assert.equal((await fetch(`${base}/screenshots/${shot.path}`)).status, 401);
  assert.equal((await fetch(`${base}/screenshots/${shot.path}`, { headers: basic(TOKEN) })).status, 200);
  await assert.rejects(call(viaHeader, 'add_screenshot', { trade_id, source_path: '/etc/hostname' }), /hosted/);
  await assert.rejects(call(viaHeader, 'add_screenshot', { trade_id, image_base64: 'AAAA', ext: 'exe' }), /only image files/);
  await assert.rejects(call(viaHeader, 'export_review', { path: path.join(tmp, 'x.md') }), /hosted/);
  assert.match((await call(viaHeader, 'export_review', {})).markdown, /## Summary/);
});

test('repeated bad auth gets throttled', async () => {
  let last;
  for (let i = 0; i < 12; i++) last = await fetch(`${base}/mcp/wrong-${i}`, { method: 'POST', headers: { 'fly-client-ip': '203.0.113.9' } });
  assert.equal(last.status, 429);
  // a different client is unaffected
  assert.equal((await fetch(`${base}/healthz`, { headers: { 'fly-client-ip': '203.0.113.10' } })).status, 200);
});
