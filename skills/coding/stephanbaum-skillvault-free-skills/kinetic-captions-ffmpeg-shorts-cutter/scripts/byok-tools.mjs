#!/usr/bin/env node
/**
 * byok-tools.mjs — Zero-dependency BYOK / .env tool runner for Kinetic Captions & Shorts Auto-Cutter (FFmpeg + ASS) (kinetic-captions-ffmpeg-shorts-cutter).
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

const SKILL_SLUG = "kinetic-captions-ffmpeg-shorts-cutter";
const COMMAND_SPECS = [
  {
    "command": "tts",
    "summary": "Synthesize voiceover/narration MP3 audio via ElevenLabs or OpenAI TTS",
    "usage": "node scripts/byok-tools.mjs tts --text \"Spoken script...\" --out ./voiceover.mp3 [--voice 21m00Tcm4TlvDq8ikWAM]",
    "hasFreeFallback": false,
    "freeFallbackNote": null,
    "envVars": [
      {
        "name": "ELEVENLABS_API_KEY",
        "provider": "ElevenLabs"
      },
      {
        "name": "OPENAI_API_KEY",
        "provider": "OpenAI Audio"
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

async function handleTts(flags) {
  const text = flags['text-file'] ? fs.readFileSync(flags['text-file'], 'utf8').trim() : String(flags.text || '').trim();
  const outPath = flags.out || './voiceover.mp3';
  if (!text) throw new Error('Usage: node scripts/byok-tools.mjs tts --text "Script..." --out ./voiceover.mp3 [--voice VOICE_ID]');

  if (process.env.ELEVENLABS_API_KEY) {
    const voiceId = flags.voice || '21m00Tcm4TlvDq8ikWAM';
    const modelId = flags.model || 'eleven_multilingual_v2';
    const resp = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${encodeURIComponent(voiceId)}`, {
      method: 'POST',
      headers: {
        'xi-api-key': process.env.ELEVENLABS_API_KEY,
        'Content-Type': 'application/json',
        Accept: 'audio/mpeg',
      },
      body: JSON.stringify({ text, model_id: modelId }),
    });
    if (!resp.ok) throw new Error(`ElevenLabs TTS failed (${resp.status}): ${await resp.text()}`);
    const buf = Buffer.from(await resp.arrayBuffer());
    fs.mkdirSync(path.dirname(path.resolve(outPath)), { recursive: true });
    fs.writeFileSync(outPath, buf);
    return { provider: 'elevenlabs', outPath, bytes: buf.length, characters: text.length, voiceId, modelId };
  }

  if (process.env.OPENAI_API_KEY) {
    const voice = flags.voice || 'alloy';
    const model = flags.model || 'gpt-4o-mini-tts';
    const resp = await fetch('https://api.openai.com/v1/audio/speech', {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${process.env.OPENAI_API_KEY}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ model, voice, input: text, response_format: 'mp3' }),
    });
    if (!resp.ok) throw new Error(`OpenAI TTS failed (${resp.status}): ${await resp.text()}`);
    const buf = Buffer.from(await resp.arrayBuffer());
    fs.mkdirSync(path.dirname(path.resolve(outPath)), { recursive: true });
    fs.writeFileSync(outPath, buf);
    return { provider: 'openai-tts', outPath, bytes: buf.length, characters: text.length, voice, model };
  }

  throw new Error('Set ELEVENLABS_API_KEY or OPENAI_API_KEY in .env (or use a connected ElevenLabs MCP).');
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
    case 'tts':
      result = await handleTts(flags);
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
