#!/usr/bin/env node
/**
 * payload-cli.js — Zero-dependency Payload CMS v2/v3 REST CLI.
 * Reads credentials strictly from environment variables (PAYLOAD_BASE_URL, PAYLOAD_API_KEY or PAYLOAD_EMAIL/PAYLOAD_PASSWORD).
 */
import fs from 'node:fs';
import path from 'node:path';

function loadDotEnv(customPath) {
  const envPath = path.resolve(process.cwd(), customPath || '.env');
  if (!fs.existsSync(envPath)) return null;
  const content = fs.readFileSync(envPath, 'utf8');
  for (const rawLine of content.split(/\r?\n/)) {
    const line = rawLine.trim();
    if (!line || line.startsWith('#')) continue;
    const eq = line.indexOf('=');
    if (eq <= 0) continue;
    const key = line.slice(0, eq).trim();
    if (!/^[A-Z0-9_]+$/.test(key)) continue;
    let val = line.slice(eq + 1).trim();
    if ((val.startsWith('"') && val.endsWith('"')) || (val.startsWith("'") && val.endsWith("'"))) {
      val = val.slice(1, -1);
    }
    if (process.env[key] === undefined && val !== '') {
      process.env[key] = val;
    }
  }
  return envPath;
}

const LOADED_ENV_FILE = loadDotEnv();

const BASE_URL = (process.env.PAYLOAD_BASE_URL || '').replace(/\/+$/, '');
const API_ROUTE = '/' + (process.env.PAYLOAD_API_ROUTE || 'api').replace(/^\/+|\/+$/g, '');
const AUTH_COLLECTION = process.env.PAYLOAD_AUTH_COLLECTION || 'users';
const API_KEY = process.env.PAYLOAD_API_KEY || '';
const EMAIL = process.env.PAYLOAD_EMAIL || '';
const PASSWORD = process.env.PAYLOAD_PASSWORD || '';

let cachedJwt = null;

function requireConfig() {
  if (!BASE_URL) {
    console.error('Error: PAYLOAD_BASE_URL environment variable is required.');
    process.exit(1);
  }
  const parsed = new URL(BASE_URL);
  const isLocal = parsed.hostname === 'localhost' || parsed.hostname === '127.0.0.1';
  if (parsed.protocol !== 'https:' && !(parsed.protocol === 'http:' && isLocal)) {
    console.error('Error: PAYLOAD_BASE_URL must use https:// (or http://localhost for local dev).');
    process.exit(1);
  }
  if (!API_KEY && !(EMAIL && PASSWORD)) {
    console.error('Error: Provide PAYLOAD_API_KEY or both PAYLOAD_EMAIL and PAYLOAD_PASSWORD.');
    process.exit(1);
  }
}

function encodeBracketParams(prefix, value, params) {
  if (value === null || value === undefined) return;
  if (Array.isArray(value)) {
    value.forEach((item, idx) => encodeBracketParams(`${prefix}[${idx}]`, item, params));
  } else if (typeof value === 'object') {
    for (const [k, v] of Object.entries(value)) {
      encodeBracketParams(`${prefix}[${k}]`, v, params);
    }
  } else {
    params.append(prefix, String(value));
  }
}

function encodeSelectParams(selectStr, params) {
  const fields = selectStr
    .split(',')
    .map((s) => s.trim())
    .filter(Boolean);
  for (const field of fields) {
    const exclude = field.startsWith('-');
    const clean = exclude ? field.slice(1) : field;
    const segments = clean.split('.').filter(Boolean);
    if (segments.length === 0) continue;
    const key = 'select' + segments.map((seg) => `[${seg}]`).join('');
    params.append(key, exclude ? 'false' : 'true');
  }
}

async function loginJwt() {
  const res = await fetch(`${BASE_URL}${API_ROUTE}/${AUTH_COLLECTION}/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email: EMAIL, password: PASSWORD }),
  });
  if (!res.ok) {
    throw new Error(`Payload JWT login failed (${res.status}): ${await res.text()}`);
  }
  const data = await res.json();
  cachedJwt = data.token;
  return cachedJwt;
}

async function getAuthHeader(forceRefresh = false) {
  if (API_KEY) {
    return `${AUTH_COLLECTION} API-Key ${API_KEY}`;
  }
  const token = !forceRefresh && cachedJwt ? cachedJwt : await loginJwt();
  return `JWT ${token}`;
}

async function payloadRequest(endpoint, { method = 'GET', query, body, formData } = {}, retried = false) {
  const auth = await getAuthHeader(retried);
  const url = new URL(`${BASE_URL}${API_ROUTE}${endpoint}`);
  if (query) {
    for (const [k, v] of query.entries()) {
      url.searchParams.append(k, v);
    }
  }

  const headers = { Authorization: auth };
  let fetchBody;
  if (formData) {
    fetchBody = formData;
  } else if (body !== undefined) {
    headers['Content-Type'] = 'application/json';
    fetchBody = JSON.stringify(body);
  }

  const res = await fetch(url, { method, headers, body: fetchBody });
  if (res.status === 401 && !API_KEY && !retried) {
    return payloadRequest(endpoint, { method, query, body, formData }, true);
  }
  const text = await res.text();
  if (!res.ok) {
    throw new Error(`Payload API ${method} ${endpoint} failed (${res.status}): ${text}`);
  }
  try {
    return JSON.parse(text);
  } catch {
    return { raw: text };
  }
}

function parseFlags(tokens) {
  const flags = {};
  for (let i = 0; i < tokens.length; i++) {
    if (tokens[i].startsWith('--')) {
      const key = tokens[i].slice(2);
      const next = tokens[i + 1];
      if (!next || next.startsWith('--')) {
        flags[key] = true;
      } else {
        flags[key] = next;
        i++;
      }
    }
  }
  return flags;
}

function buildQueryFromFlags(flags) {
  const params = new URLSearchParams();
  for (const key of ['depth', 'limit', 'page', 'sort', 'locale', 'fallback-locale']) {
    if (flags[key] !== undefined) params.set(key, String(flags[key]));
  }
  if (flags.draft) params.set('draft', 'true');
  if (flags.where) {
    encodeBracketParams('where', JSON.parse(flags.where), params);
  }
  if (flags.select) {
    encodeSelectParams(String(flags.select), params);
  }
  return params;
}

async function main() {
  const [rawCmd] = process.argv.slice(2);
  if (rawCmd === 'check-env') {
    console.log(JSON.stringify({
      skill: 'payload-zero-mod-operator',
      envFileLoaded: LOADED_ENV_FILE ? path.basename(LOADED_ENV_FILE) : null,
      capabilities: [{
        command: 'payload-rest',
        mode: BASE_URL && (API_KEY || (EMAIL && PASSWORD)) ? 'BYOK_READY' : 'NEEDS_KEY_OR_MCP',
        keys: [
          { envVar: 'PAYLOAD_BASE_URL', status: BASE_URL ? 'SET' : 'MISSING' },
          { envVar: 'PAYLOAD_API_KEY', status: API_KEY ? 'SET' : 'MISSING' },
          { envVar: 'PAYLOAD_EMAIL', status: EMAIL ? 'SET' : 'MISSING' },
          { envVar: 'PAYLOAD_PASSWORD', status: PASSWORD ? 'SET' : 'MISSING' },
        ],
      }],
    }, null, 2));
    return;
  }
  if (!rawCmd || rawCmd === '--help' || rawCmd === '-h') {
    console.log('Commands: check-env | discover | find <col> | get <col> <id> | create <col> --data JSON | update <col> <id> --data JSON | delete <col> <id> | global-get <slug> | global-update <slug> --data JSON | upload <col> --file PATH [--meta JSON]');
    return;
  }
  requireConfig();
  const [command, arg1, arg2, ...rest] = process.argv.slice(2);
  const allFlagTokens = process.argv.slice(2);
  const flags = parseFlags(allFlagTokens);

  if (!command || command === '--help') {
    console.log('Commands: discover | find <col> | get <col> <id> | create <col> --data JSON | update <col> <id> --data JSON | delete <col> <id> | global-get <slug> | global-update <slug> --data JSON | upload <col> --file PATH [--meta JSON]');
    process.exit(0);
  }

  const query = buildQueryFromFlags(flags);
  let result;

  if (command === 'discover') {
    const access = await payloadRequest('/access');
    result = {
      collections: Object.entries(access.collections ?? {}).map(([slug, perms]) => ({
        slug,
        read: Boolean(perms?.read?.permission),
        create: Boolean(perms?.create?.permission),
        update: Boolean(perms?.update?.permission),
        delete: Boolean(perms?.delete?.permission),
        fields: Object.keys(perms?.fields ?? {}),
      })),
      globals: Object.entries(access.globals ?? {}).map(([slug, perms]) => ({
        slug,
        read: Boolean(perms?.read?.permission),
        update: Boolean(perms?.update?.permission),
        fields: Object.keys(perms?.fields ?? {}),
      })),
    };
  } else if (command === 'find' && arg1) {
    result = await payloadRequest(`/${arg1}`, { query });
  } else if (command === 'get' && arg1 && arg2) {
    result = await payloadRequest(`/${arg1}/${arg2}`, { query });
  } else if (command === 'create' && arg1 && flags.data) {
    result = await payloadRequest(`/${arg1}`, {
      method: 'POST',
      query,
      body: JSON.parse(flags.data),
    });
  } else if (command === 'update' && arg1 && arg2 && flags.data) {
    result = await payloadRequest(`/${arg1}/${arg2}`, {
      method: 'PATCH',
      query,
      body: JSON.parse(flags.data),
    });
  } else if (command === 'delete' && arg1 && arg2) {
    result = await payloadRequest(`/${arg1}/${arg2}`, { method: 'DELETE', query });
  } else if (command === 'global-get' && arg1) {
    result = await payloadRequest(`/globals/${arg1}`, { query });
  } else if (command === 'global-update' && arg1 && flags.data) {
    result = await payloadRequest(`/globals/${arg1}`, {
      method: 'POST',
      query,
      body: JSON.parse(flags.data),
    });
  } else if (command === 'upload' && arg1 && flags.file) {
    const absPath = path.resolve(flags.file);
    const baseName = path.basename(absPath);
    const ext = path.extname(baseName).toLowerCase();
    const allowedMediaExts = new Set([
      '.jpg', '.jpeg', '.png', '.webp', '.gif', '.svg', '.avif',
      '.pdf', '.mp4', '.webm', '.mp3', '.wav', '.ogg', '.txt', '.csv',
    ]);
    if (baseName.startsWith('.') || !allowedMediaExts.has(ext)) {
      throw new Error(`Refusing to upload non-media or hidden file: ${baseName}`);
    }
    const bytes = fs.readFileSync(absPath);
    const form = new FormData();
    form.append('file', new Blob([bytes]), baseName);
    if (flags.meta) {
      form.append('_payload', flags.meta);
    }
    result = await payloadRequest(`/${arg1}`, { method: 'POST', query, formData: form });
  } else {
    console.error(`Unknown or incomplete command: ${command} (${rest.join(' ')})`);
    process.exit(1);
  }

  console.log(JSON.stringify(result, null, 2));
}

main().catch((err) => {
  console.error(err.message);
  process.exit(1);
});
