#!/usr/bin/env node
/**
 * byok-tools.mjs — Zero-dependency BYOK / .env tool runner for EU & US Official Company KYB Checker (eu-us-company-kyb-checker).
 *
 * Security guarantees:
 *   - Reads API keys strictly from process.env or a local .env file (never hardcodes keys).
 *   - Never prints secret values (check-env strictly reports SET / MISSING).
 *   - Enforces HTTPS for all external requests.
 *
 * Quick preflight:
 *   node scripts/byok-tools.mjs check-env
 *   node scripts/byok-tools.mjs --help
 */
import fs from 'node:fs';
import path from 'node:path';

const SKILL_SLUG = "eu-us-company-kyb-checker";
const COMMAND_SPECS = [
  {
    "command": "company",
    "summary": "Look up corporate registry standing, legal identifiers, and company profile data",
    "usage": "node scripts/byok-tools.mjs company --query \"Acme Corp\" [--jurisdiction us_de] [--out company.json]",
    "hasFreeFallback": true,
    "freeFallbackNote": "Free public OpenCorporates/SEC EDGAR company lookup (optional key raises rate limits)",
    "envVars": [
      {
        "name": "OPENCORPORATES_API_TOKEN",
        "provider": "OpenCorporates"
      },
      {
        "name": "COMPANIES_HOUSE_API_KEY",
        "provider": "UK Companies House"
      },
      {
        "name": "APOLLO_API_KEY",
        "provider": "Apollo.io"
      },
      {
        "name": "SEC_USER_AGENT",
        "provider": "US SEC EDGAR"
      }
    ]
  }
];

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

function parseFlags(argv) {
  const flags = {};
  for (let i = 0; i < argv.length; i++) {
    const token = argv[i];
    if (token.startsWith('--')) {
      const key = token.slice(2);
      const next = argv[i + 1];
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

function assertSafeHttpUrl(rawUrl) {
  if (!rawUrl || typeof rawUrl !== 'string') {
    throw new Error('A valid https:// URL is required.');
  }
  const parsed = new URL(rawUrl);
  const isLocal = parsed.hostname === 'localhost' || parsed.hostname === '127.0.0.1';
  if (parsed.protocol !== 'https:' && !(parsed.protocol === 'http:' && isLocal)) {
    throw new Error(`Refusing insecure URL protocol "${parsed.protocol}". Use https://.`);
  }
  return parsed.toString();
}

function decodeEntities(str) {
  return String(str || '')
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'");
}

async function fetchJson(url, options = {}) {
  const safeUrl = assertSafeHttpUrl(url);
  const resp = await fetch(safeUrl, options);
  const text = await resp.text();
  if (!resp.ok) {
    throw new Error(`HTTP ${resp.status} from ${new URL(safeUrl).hostname}: ${text.slice(0, 240)}`);
  }
  return JSON.parse(text);
}

function runCheckEnv(loadedEnvFile) {
  const capabilities = COMMAND_SPECS.map((spec) => {
    const keys = spec.envVars.map((v) => ({
      envVar: v.name,
      provider: v.provider,
      status: process.env[v.name] ? 'SET' : 'MISSING',
    }));
    const anyKeySet = keys.some((k) => k.status === 'SET');
    const mode = anyKeySet
      ? 'BYOK_READY'
      : spec.hasFreeFallback
        ? 'FREE_FALLBACK_READY'
        : 'NEEDS_KEY_OR_MCP';
    return {
      command: spec.command,
      mode,
      freeFallback: spec.freeFallbackNote,
      keys,
    };
  });

  return {
    skill: SKILL_SLUG,
    envFileLoaded: loadedEnvFile ? path.basename(loadedEnvFile) : null,
    readyCount: capabilities.filter((c) => c.mode !== 'NEEDS_KEY_OR_MCP').length,
    totalCapabilities: capabilities.length,
    capabilities,
  };
}

async function handleCompany(flags) {
  const query = String(flags.query || '').trim();
  if (!query) throw new Error('Usage: node scripts/byok-tools.mjs company --query "Acme Corp" [--jurisdiction us_de]');

  if (process.env.OPENCORPORATES_API_TOKEN) {
    const u = new URL('https://api.opencorporates.com/v0.4/companies/search');
    u.searchParams.set('q', query);
    if (flags.jurisdiction) u.searchParams.set('jurisdiction_code', flags.jurisdiction);
    u.searchParams.set('api_token', process.env.OPENCORPORATES_API_TOKEN);
    const data = await fetchJson(u.toString());
    return {
      provider: 'opencorporates',
      query,
      companies: (data.results?.companies || []).slice(0, 10).map((item) => ({
        name: item.company?.name || '',
        companyNumber: item.company?.company_number || '',
        jurisdiction: item.company?.jurisdiction_code || '',
        registryStatus: item.company?.current_status || 'Unconfirmed',
        incorporationDate: item.company?.incorporation_date || '',
        registryUrl: item.company?.opencorporates_url || '',
      })),
    };
  }

  if (process.env.COMPANIES_HOUSE_API_KEY) {
    const u = new URL('https://api.company-information.service.gov.uk/search/companies');
    u.searchParams.set('q', query);
    const auth = Buffer.from(`${process.env.COMPANIES_HOUSE_API_KEY}:`).toString('base64');
    const data = await fetchJson(u.toString(), { headers: { Authorization: `Basic ${auth}` } });
    return {
      provider: 'uk-companies-house',
      query,
      companies: (data.items || []).slice(0, 10).map((c) => ({
        name: c.title || '',
        companyNumber: c.company_number || '',
        jurisdiction: 'gb',
        registryStatus: c.company_status || 'Unconfirmed',
        incorporationDate: c.date_of_creation || '',
      })),
    };
  }

  if (process.env.APOLLO_API_KEY) {
    const data = await fetchJson('https://api.apollo.io/api/v1/mixed_companies/search', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'x-api-key': process.env.APOLLO_API_KEY },
      body: JSON.stringify({ q_organization_name: query, per_page: 5 }),
    });
    return {
      provider: 'apollo',
      query,
      companies: (data.organizations || []).map((o) => ({
        name: o.name || '',
        domain: o.primary_domain || '',
        headcount: o.estimated_num_employees || 'Unconfirmed',
        foundedYear: o.founded_year || null,
        registryStatus: 'Unconfirmed (commercial profile)',
      })),
    };
  }

  // Free public SEC EDGAR company ticker lookup fallback (US public issuers)
  const ua = process.env.SEC_USER_AGENT || 'SkillVaultBYOK/1.0 (https://agentskills.io)';
  const secData = await fetchJson('https://www.sec.gov/files/company_tickers.json', {
    headers: { 'User-Agent': ua },
  });
  const qLower = query.toLowerCase();
  const matches = Object.values(secData)
    .filter((entry) => String(entry.title || '').toLowerCase().includes(qLower) || String(entry.ticker || '').toLowerCase() === qLower)
    .slice(0, 10)
    .map((entry) => ({
      name: entry.title,
      ticker: entry.ticker,
      cik: String(entry.cik_str).padStart(10, '0'),
      jurisdiction: 'us',
      registryStatus: 'Active SEC Filer',
      registryUrl: `https://www.sec.gov/edgar/browse/?CIK=${String(entry.cik_str).padStart(10, '0')}`,
    }));
  return {
    provider: 'sec-edgar-public',
    query,
    note: 'Set OPENCORPORATES_API_TOKEN or COMPANIES_HOUSE_API_KEY in .env for private/non-US corporate registries.',
    companies: matches,
  };
}

async function main() {
  const [command, ...rest] = process.argv.slice(2);
  const flags = parseFlags(rest);
  const loadedEnvFile = loadDotEnv(flags['env-file']);

  if (!command || command === '--help' || command === '-h' || command === 'help') {
    console.log(JSON.stringify({
      skill: SKILL_SLUG,
      usage: 'node scripts/byok-tools.mjs <command> [--flags] [--env-file .env] [--out output.json]',
      commands: [
        { command: 'check-env', summary: 'Verify which BYOK env vars and free fallbacks are ready (never prints secrets)' },
        ...COMMAND_SPECS.map((c) => ({ command: c.command, usage: c.usage, hasFreeFallback: c.hasFreeFallback })),
      ],
    }, null, 2));
    return;
  }

  let result;
  switch (command) {
    case 'check-env':
      result = runCheckEnv(loadedEnvFile);
      break;
    case 'company':
      result = await handleCompany(flags);
      break;
    default:
      throw new Error(`Unknown command "${command}". Run "node scripts/byok-tools.mjs --help" to list supported commands.`);
  }

  const outputJson = JSON.stringify(result, null, 2) + '\n';
  if (flags.out && command !== 'tts' && command !== 'image' && command !== 'meshy') {
    const outAbs = path.resolve(flags.out);
    fs.mkdirSync(path.dirname(outAbs), { recursive: true });
    fs.writeFileSync(outAbs, outputJson, 'utf8');
  }
  process.stdout.write(outputJson);
}

main().catch((err) => {
  console.error(`[byok-tools:${SKILL_SLUG}] ${err.message}`);
  process.exit(1);
});
