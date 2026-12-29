#!/usr/bin/env node
/**
 * shorts-hook-scorer.js — Deterministic 5-lever short-form video hook scorer.
 * Zero external dependencies. Runs offline ($0.00).
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const SLOW_INTRO_RX = /^(hey guys|hi everyone|hello everyone|welcome back|in this video|today i want|today we're going|so basically)/i;
const CURIOSITY_RX = /(\?|why|how|secret|never|stop|mistake|instead|nobody|actually|truth|before you|what happens)/i;
const SPECIFICITY_RX = /(\d+|\$|%|x\b|seconds?|minutes?|days?|hours?|weeks?|zero|one)/i;

function parseArgs(argv) {
  const args = {};
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--input' && argv[i + 1]) args.input = argv[++i];
    else if (argv[i] === '--out-dir' && argv[i + 1]) args.outDir = argv[++i];
  }
  return args;
}

export function scoreSingleHook(hookObj) {
  const text = typeof hookObj === 'string' ? hookObj : String(hookObj.text ?? '');
  const visualCue = typeof hookObj === 'object' && hookObj.visualCue ? String(hookObj.visualCue).trim() : '';
  const words = text.trim().split(/\s+/).filter(Boolean);
  const wordCount = words.length;
  const estSeconds = Math.round((wordCount / 2.5) * 10) / 10; // ~150 WPM rapid pacing

  const speedPts = wordCount > 0 && wordCount <= 12 ? 20 : wordCount <= 16 ? 10 : 0;
  const specificityPts = SPECIFICITY_RX.test(text) ? 20 : 4;
  const curiosityPts = CURIOSITY_RX.test(text) ? 20 : 5;
  const noSlowIntroPts = SLOW_INTRO_RX.test(text.trim()) ? 0 : 20;
  const visualPts = visualCue.length >= 6 ? 20 : 10;

  const score = speedPts + specificityPts + curiosityPts + noSlowIntroPts + visualPts;
  const verdict = score >= 80 ? 'SHOOT_NOW' : score >= 55 ? 'TIGHTEN_HOOK' : 'REWRITE_KILL_INTRO';

  const issues = [];
  if (noSlowIntroPts === 0) issues.push('Cut slow throat-clearing intro.');
  if (speedPts < 20) issues.push(`Too long (${wordCount} words / ~${estSeconds}s) — aim for <= 12 words.`);
  if (specificityPts < 20) issues.push('Add a hard number, dollar amount, or timeframe.');
  if (curiosityPts < 20) issues.push('Add tension or a curiosity gap.');
  if (visualPts < 20) issues.push('Add a crisp first-frame visual cue.');

  return { text, wordCount, estSeconds, score, verdict, issues };
}

export function scoreHookBatch(input) {
  const hooks = Array.isArray(input.hooks) ? input.hooks : [];
  const scored = hooks.map(scoreSingleHook).sort((a, b) => b.score - a.score);
  return {
    topic: input.topic || 'Untitled Short',
    winner: scored[0] || null,
    totalHooks: scored.length,
    results: scored,
  };
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  if (!args.input) {
    console.error('Usage: node scripts/shorts-hook-scorer.js --input <hooks.json> [--out-dir ./shorts-hooks-output]');
    process.exit(1);
  }
  const input = JSON.parse(fs.readFileSync(path.resolve(args.input), 'utf8'));
  const result = scoreHookBatch(input);
  if (args.outDir) {
    const dir = path.resolve(args.outDir);
    fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, 'hooks-ranked.json'), JSON.stringify(result, null, 2) + '\n', 'utf8');
  }
  console.log(JSON.stringify(result, null, 2));
}

const isDirect = process.argv[1] && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url));
if (isDirect) main();
