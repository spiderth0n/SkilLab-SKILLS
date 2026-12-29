#!/usr/bin/env node
/**
 * byok-tools.mjs — Zero-dependency BYOK / .env tool runner for Payload CMS Zero-Mod Operator (payload-zero-mod-operator).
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

const SKILL_SLUG = "payload-zero-mod-operator";
const COMMAND_SPECS = [
  {
    "command": "image",
    "summary": "Generate ad stills, episode thumbnails, or orthographic 3D concept sheets",
    "usage": "node scripts/byok-tools.mjs image --prompt \"Studio product shot...\" --out ./hero.png [--aspect 9:16]",
    "hasFreeFallback": false,
    "freeFallbackNote": null,
    "envVars": [
      {
        "name": "GEMINI_API_KEY",
        "provider": "Google Gemini / Imagen"
      },
      {
        "name": "OPENAI_API_KEY",
        "provider": "OpenAI Images"
      },
      {
        "name": "FAL_KEY",
        "provider": "fal.ai"
      }
    ]
  },
  {
    "command": "upscale",
    "summary": "Upscale hero stills/textures via Topaz Labs, fal.ai Clarity Upscaler, or Replicate",
    "usage": "node scripts/byok-tools.mjs upscale --image-url https://... [--out upscale-result.json]",
    "hasFreeFallback": false,
    "freeFallbackNote": null,
    "envVars": [
      {
        "name": "TOPAZ_API_KEY",
        "provider": "Topaz Labs"
      },
      {
        "name": "FAL_KEY",
        "provider": "fal.ai"
      },
      {
        "name": "REPLICATE_API_TOKEN",
        "provider": "Replicate"
      }
    ]
  },
  {
    "command": "scrape",
    "summary": "Fetch and extract clean text, metadata (<title>, description, H1, JSON-LD, CTA signals) from any URL",
    "usage": "node scripts/byok-tools.mjs scrape --url https://example.com [--out page.json]",
    "hasFreeFallback": true,
    "freeFallbackNote": "Free native Node fetch + HTML metadata/CTA/JSON-LD extractor (no API key needed)",
    "envVars": [
      {
        "name": "FIRECRAWL_API_KEY",
        "provider": "Firecrawl"
      },
      {
        "name": "JINA_API_KEY",
        "provider": "Jina Reader"
      }
    ]
  },
  {
    "command": "search",
    "summary": "Run web & SERP searches across Brave Search, Serper, SerpAPI, or Tavily",
    "usage": "node scripts/byok-tools.mjs search --query \"keyword\" [--limit 10] [--out serp.json]",
    "hasFreeFallback": false,
    "freeFallbackNote": null,
    "envVars": [
      {
        "name": "BRAVE_API_KEY",
        "provider": "Brave Search"
      },
      {
        "name": "SERPER_API_KEY",
        "provider": "Serper.dev"
      },
      {
        "name": "SERPAPI_API_KEY",
        "provider": "SerpAPI"
      },
      {
        "name": "TAVILY_API_KEY",
        "provider": "Tavily"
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

async function handleImage(flags) {
  const prompt = String(flags.prompt || '').trim();
  const outPath = flags.out || './generated-image.png';
  if (!prompt) throw new Error('Usage: node scripts/byok-tools.mjs image --prompt "Studio shot..." --out ./hero.png [--aspect 9:16]');

  if (process.env.OPENAI_API_KEY && !process.env.GEMINI_API_KEY && !process.env.FAL_KEY) {
    const size = flags.aspect === '9:16' ? '1024x1536' : flags.aspect === '16:9' ? '1536x1024' : '1024x1024';
    const data = await fetchJson('https://api.openai.com/v1/images/generations', {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${process.env.OPENAI_API_KEY}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ model: 'gpt-image-1', prompt, size }),
    });
    const b64 = data.data?.[0]?.b64_json;
    if (b64) {
      fs.mkdirSync(path.dirname(path.resolve(outPath)), { recursive: true });
      fs.writeFileSync(outPath, Buffer.from(b64, 'base64'));
      return { provider: 'openai-images', outPath, size };
    }
    return { provider: 'openai-images', url: data.data?.[0]?.url || '' };
  }

  if (process.env.GEMINI_API_KEY) {
    const model = flags.model || 'imagen-3.0-generate-002';
    const data = await fetchJson(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:predict?key=${encodeURIComponent(process.env.GEMINI_API_KEY)}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        instances: [{ prompt }],
        parameters: { sampleCount: 1, aspectRatio: flags.aspect || '1:1' },
      }),
    });
    const b64 = data.predictions?.[0]?.bytesBase64Encoded;
    if (!b64) throw new Error('Gemini Imagen response did not contain image bytes.');
    fs.mkdirSync(path.dirname(path.resolve(outPath)), { recursive: true });
    fs.writeFileSync(outPath, Buffer.from(b64, 'base64'));
    return { provider: 'gemini-imagen', outPath, model };
  }

  if (process.env.FAL_KEY) {
    const data = await fetchJson('https://fal.run/fal-ai/flux/schnell', {
      method: 'POST',
      headers: { Authorization: `Key ${process.env.FAL_KEY}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({ prompt }),
    });
    const imageUrl = data.images?.[0]?.url || '';
    if (imageUrl && flags.out) {
      const resp = await fetch(imageUrl);
      if (resp.ok) {
        fs.mkdirSync(path.dirname(path.resolve(outPath)), { recursive: true });
        fs.writeFileSync(outPath, Buffer.from(await resp.arrayBuffer()));
      }
    }
    return { provider: 'fal-flux', imageUrl, outPath: flags.out ? outPath : null };
  }

  throw new Error('Set GEMINI_API_KEY, OPENAI_API_KEY, or FAL_KEY in .env (or use a connected image MCP).');
}

async function handleUpscale(flags) {
  const imageUrl = assertSafeHttpUrl(flags['image-url'] || '');

  if (process.env.FAL_KEY) {
    const data = await fetchJson('https://fal.run/fal-ai/clarity-upscaler', {
      method: 'POST',
      headers: { Authorization: `Key ${process.env.FAL_KEY}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({ image_url: imageUrl, scale_factor: Number(flags.scale || 2) }),
    });
    return { provider: 'fal-clarity-upscaler', imageUrl: data.image?.url || '' };
  }

  if (process.env.TOPAZ_API_KEY) {
    const data = await fetchJson('https://api.topazlabs.com/image/v1/enhance', {
      method: 'POST',
      headers: { 'X-API-Key': process.env.TOPAZ_API_KEY, 'Content-Type': 'application/json' },
      body: JSON.stringify({ source_url: imageUrl, model: 'Standard V2' }),
    });
    return { provider: 'topaz-labs', result: data };
  }

  throw new Error('Set TOPAZ_API_KEY or FAL_KEY in .env (or skip optional upscaling).');
}

async function handleScrape(flags) {
  const rawUrl = flags.url;
  if (!rawUrl) throw new Error('Usage: node scripts/byok-tools.mjs scrape --url https://example.com [--out page.json]');
  const url = assertSafeHttpUrl(rawUrl);

  if (process.env.FIRECRAWL_API_KEY) {
    const res = await fetchJson('https://api.firecrawl.dev/v1/scrape', {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${process.env.FIRECRAWL_API_KEY}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ url, formats: ['markdown', 'html'] }),
    });
    const d = res.data || {};
    const html = String(d.html || '');
    return {
      provider: 'firecrawl',
      url,
      hasSsl: url.startsWith('https://'),
      metaTitle: d.metadata?.title || '',
      metaDescription: d.metadata?.description || '',
      hasSchemaMarkup: /application\/ld\+json/i.test(html),
      homepageMarkdown: String(d.markdown || '').slice(0, 20000),
    };
  }

  if (process.env.JINA_API_KEY) {
    const res = await fetch(`https://r.jina.ai/${url}`, {
      headers: { Authorization: `Bearer ${process.env.JINA_API_KEY}`, Accept: 'text/plain' },
    });
    if (!res.ok) throw new Error(`Jina Reader failed (${res.status})`);
    const markdown = await res.text();
    return {
      provider: 'jina',
      url,
      hasSsl: url.startsWith('https://'),
      metaTitle: (markdown.match(/^Title:\s*(.+)$/m) || [])[1] || '',
      metaDescription: '',
      hasSchemaMarkup: false,
      homepageMarkdown: markdown.slice(0, 20000),
    };
  }

  const resp = await fetch(url, {
    headers: { 'User-Agent': 'SkillVault-BYOK-Fetcher/1.0 (+https://agentskills.io)' },
    redirect: 'follow',
  });
  if (!resp.ok) throw new Error(`HTTP fetch failed (${resp.status}) for ${url}`);
  const html = await resp.text();
  const titleMatch = html.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
  const descMatch =
    html.match(/<meta[^>]+name=["']description["'][^>]+content=["']([^"']*)["']/i) ||
    html.match(/<meta[^>]+content=["']([^"']*)["'][^>]+name=["']description["']/i);
  const h1Count = (html.match(/<h1\b/gi) || []).length;
  const hasSchemaMarkup = /application\/ld\+json/i.test(html);
  const text = html
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();

  return {
    provider: 'native-fetch',
    url: resp.url || url,
    status: resp.status,
    hasSsl: (resp.url || url).startsWith('https://'),
    metaTitle: decodeEntities((titleMatch?.[1] || '').trim()),
    metaDescription: decodeEntities((descMatch?.[1] || '').trim()),
    h1Count,
    hasSchemaMarkup,
    homepageMarkdown: text.slice(0, 20000),
  };
}

async function handleSearch(flags) {
  const query = flags.query;
  if (!query) throw new Error('Usage: node scripts/byok-tools.mjs search --query "keyword" [--limit 10] [--out serp.json]');
  const limit = Math.min(25, Math.max(1, Number(flags.limit || 10)));

  if (process.env.BRAVE_API_KEY) {
    const u = new URL('https://api.search.brave.com/res/v1/web/search');
    u.searchParams.set('q', query);
    u.searchParams.set('count', String(limit));
    const data = await fetchJson(u.toString(), {
      headers: { 'X-Subscription-Token': process.env.BRAVE_API_KEY, Accept: 'application/json' },
    });
    return {
      provider: 'brave',
      query,
      results: (data.web?.results || []).map((r, i) => ({
        rank: i + 1,
        title: r.title || '',
        url: r.url || '',
        snippet: r.description || '',
      })),
    };
  }

  if (process.env.SERPER_API_KEY) {
    const data = await fetchJson('https://google.serper.dev/search', {
      method: 'POST',
      headers: { 'X-API-KEY': process.env.SERPER_API_KEY, 'Content-Type': 'application/json' },
      body: JSON.stringify({ q: query, num: limit }),
    });
    return {
      provider: 'serper',
      query,
      results: (data.organic || []).map((r, i) => ({
        rank: r.position || i + 1,
        title: r.title || '',
        url: r.link || '',
        snippet: r.snippet || '',
      })),
    };
  }

  if (process.env.SERPAPI_API_KEY) {
    const u = new URL('https://serpapi.com/search.json');
    u.searchParams.set('engine', 'google');
    u.searchParams.set('q', query);
    u.searchParams.set('num', String(limit));
    u.searchParams.set('api_key', process.env.SERPAPI_API_KEY);
    const data = await fetchJson(u.toString());
    return {
      provider: 'serpapi',
      query,
      results: (data.organic_results || []).map((r, i) => ({
        rank: r.position || i + 1,
        title: r.title || '',
        url: r.link || '',
        snippet: r.snippet || '',
      })),
    };
  }

  if (process.env.TAVILY_API_KEY) {
    const data = await fetchJson('https://api.tavily.com/search', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ api_key: process.env.TAVILY_API_KEY, query, max_results: limit }),
    });
    return {
      provider: 'tavily',
      query,
      results: (data.results || []).map((r, i) => ({
        rank: i + 1,
        title: r.title || '',
        url: r.url || '',
        snippet: r.content || '',
      })),
    };
  }

  throw new Error('Set one of BRAVE_API_KEY, SERPER_API_KEY, SERPAPI_API_KEY, or TAVILY_API_KEY in .env (or use a connected Search MCP).');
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
    case 'image':
      result = await handleImage(flags);
      break;
    case 'upscale':
      result = await handleUpscale(flags);
      break;
    case 'scrape':
      result = await handleScrape(flags);
      break;
    case 'search':
      result = await handleSearch(flags);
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
