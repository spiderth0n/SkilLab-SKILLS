#!/usr/bin/env node
/**
 * kinetic-captions-builder.js — Deterministic 9:16 ASS kinetic caption & FFmpeg script generator.
 * Zero external dependencies. Runs offline ($0.00).
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const STYLE_PRESETS = {
  'hormozi-pop': {
    fontName: 'Impact',
    fontSize: 82,
    primaryColour: '&H00FFFFFF',
    secondaryColour: '&H0039FFB4',
    outlineColour: '&H00000000',
    backColour: '&H80000000',
    bold: -1,
    borderStyle: 1,
    outline: 6,
    shadow: 3,
    uppercase: true,
    accentTag: '{\\c&H0039FFB4&\\fscx114\\fscy114}',
    resetTag: '{\\c&H00FFFFFF&\\fscx100\\fscy100}',
  },
  'karaoke-kf': {
    fontName: 'Arial Black',
    fontSize: 74,
    primaryColour: '&H0018E5FF',
    secondaryColour: '&H00FFFFFF',
    outlineColour: '&H000A0C10',
    backColour: '&H80000000',
    bold: -1,
    borderStyle: 1,
    outline: 5,
    shadow: 2,
    uppercase: false,
    accentTag: '',
    resetTag: '',
  },
  'highlight-pill': {
    fontName: 'Arial',
    fontSize: 66,
    primaryColour: '&H00FFFFFF',
    secondaryColour: '&H0000E5FF',
    outlineColour: '&H00101218',
    backColour: '&HC0101218',
    bold: -1,
    borderStyle: 3,
    outline: 14,
    shadow: 0,
    uppercase: false,
    accentTag: '{\\c&H009A4FFF&}',
    resetTag: '{\\c&H00FFFFFF&}',
  },
};

function parseArgs(argv) {
  const args = {};
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--input' && argv[i + 1]) args.input = argv[++i];
    else if (argv[i] === '--out-dir' && argv[i + 1]) args.outDir = argv[++i];
    else if (argv[i] === '--style' && argv[i + 1]) args.style = argv[++i];
  }
  return args;
}

function parseTimestampSec(str) {
  const clean = String(str).trim().replace(',', '.');
  const parts = clean.split(':').map(Number);
  if (parts.some((n) => !Number.isFinite(n))) return 0;
  if (parts.length === 3) return parts[0] * 3600 + parts[1] * 60 + parts[2];
  if (parts.length === 2) return parts[0] * 60 + parts[1];
  return parts[0] || 0;
}

function formatAssTime(sec) {
  const safe = Math.max(0, sec);
  const h = Math.floor(safe / 3600);
  const m = Math.floor((safe % 3600) / 60);
  const s = Math.floor(safe % 60);
  const cs = Math.min(99, Math.round((safe - Math.floor(safe)) * 100));
  return (
    h +
    ':' +
    String(m).padStart(2, '0') +
    ':' +
    String(s).padStart(2, '0') +
    '.' +
    String(cs).padStart(2, '0')
  );
}

function parseSubtitleTextToWords(raw) {
  const cleaned = String(raw || '')
    .replace(/^WEBVTT[^\n]*\n+/i, '')
    .trim();
  const blocks = cleaned.split(/\r?\n\r?\n+/);
  const words = [];
  for (const block of blocks) {
    const lines = block.split(/\r?\n/).map((l) => l.trim()).filter(Boolean);
    const timeIdx = lines.findIndex((l) => l.includes('-->'));
    if (timeIdx === -1) continue;
    const [startRaw, endRaw] = lines[timeIdx].split('-->').map((s) => s.trim().split(/\s+/)[0]);
    const start = parseTimestampSec(startRaw);
    const end = Math.max(start + 0.1, parseTimestampSec(endRaw));
    const text = lines
      .slice(timeIdx + 1)
      .join(' ')
      .replace(/<[^>]+>/g, '')
      .trim();
    const tokens = text.split(/\s+/).filter(Boolean);
    if (!tokens.length) continue;
    const step = (end - start) / tokens.length;
    tokens.forEach((word, i) => {
      words.push({
        word,
        start: Math.round((start + i * step) * 1000) / 1000,
        end: Math.round((start + (i + 1) * step) * 1000) / 1000,
      });
    });
  }
  return words;
}

function wrapChunkLines(words, maxCharsPerLine = 18) {
  const lines = [];
  let current = '';
  for (const w of words) {
    const next = current ? current + ' ' + w : w;
    if (current && next.length > maxCharsPerLine) {
      lines.push(current);
      current = w;
    } else {
      current = next;
    }
  }
  if (current) lines.push(current);
  return lines;
}

export function buildKineticCaptions(input) {
  const styleKey = STYLE_PRESETS[input?.style] ? input.style : 'hormozi-pop';
  const preset = STYLE_PRESETS[styleKey];
  const width = Number(input?.width) || 1080;
  const height = Number(input?.height) || 1920;
  const marginBottom = input?.marginBottom !== undefined ? Number(input.marginBottom) : 420;
  const marginLeft = input?.marginLeft !== undefined ? Number(input.marginLeft) : 80;
  const marginRight = input?.marginRight !== undefined ? Number(input.marginRight) : 160;
  const maxWordsPerChunk = Math.max(1, Math.min(5, Number(input?.maxWordsPerChunk) || 3));
  const maxCharsPerLine = Math.max(10, Math.min(32, Number(input?.maxCharsPerLine) || 18));
  const sourceVideo = String(input?.sourceVideo || 'input.mp4').trim();
  const outputVideo = String(input?.outputVideo || 'output-short.mp4').trim();

  let rawWords = [];
  if (Array.isArray(input?.words) && input.words.length > 0) {
    rawWords = input.words
      .map((w) => ({
        word: String(w.word ?? w.text ?? '').trim(),
        start: Number(w.start ?? 0),
        end: Number(w.end ?? (Number(w.start ?? 0) + 0.3)),
      }))
      .filter((w) => w.word.length > 0);
  } else if (typeof input?.srt === 'string' && input.srt.trim()) {
    rawWords = parseSubtitleTextToWords(input.srt);
  } else if (typeof input?.vtt === 'string' && input.vtt.trim()) {
    rawWords = parseSubtitleTextToWords(input.vtt);
  }

  rawWords.sort((a, b) => a.start - b.start);

  // Group into tight 2-4 word vertical chunks
  const chunks = [];
  let buf = [];
  for (let i = 0; i < rawWords.length; i++) {
    buf.push(rawWords[i]);
    const gap = i < rawWords.length - 1 ? rawWords[i + 1].start - rawWords[i].end : 99;
    const punctBreak = /[.!?]$/.test(rawWords[i].word);
    if (buf.length >= maxWordsPerChunk || punctBreak || gap > 0.45 || i === rawWords.length - 1) {
      const start = buf[0].start;
      const end = Math.max(start + 0.12, buf[buf.length - 1].end);
      chunks.push({ words: buf, start, end });
      buf = [];
    }
  }

  const warnings = [];
  const safeZoneViolations = [];
  if (height >= width) {
    if (marginBottom < 320) {
      safeZoneViolations.push('Bottom margin ' + marginBottom + 'px < 320px safe floor (overlaps TikTok/Reels caption bar).');
    }
    if (marginRight < 140) {
      safeZoneViolations.push('Right margin ' + marginRight + 'px < 140px safe floor (overlaps Like/Comment/Share buttons).');
    }
  }

  let maxCps = 0;
  const dialogues = [];
  const cueMetrics = [];

  for (let idx = 0; idx < chunks.length; idx++) {
    const chunk = chunks[idx];
    const duration = Math.max(0.12, chunk.end - chunk.start);
    const displayWords = chunk.words.map((w) => (preset.uppercase ? w.word.toUpperCase() : w.word));
    const plainText = displayWords.join(' ');
    const cps = Math.round((plainText.length / duration) * 10) / 10;
    if (cps > maxCps) maxCps = cps;
    if (cps > 22) {
      warnings.push('Cue #' + (idx + 1) + ' reads at ' + cps + ' chars/sec (> 22 CPS limit): "' + plainText + '"');
    }

    let assText = '';
    if (styleKey === 'karaoke-kf') {
      assText = chunk.words
        .map((w, wi) => {
          const cs = Math.max(8, Math.round((Math.max(0.08, w.end - w.start)) * 100));
          return '{\\kf' + cs + '}' + displayWords[wi];
        })
        .join(' ');
    } else {
      const wrapped = wrapChunkLines(displayWords, maxCharsPerLine);
      const flatLine = wrapped.join('\\N');
      if (styleKey === 'hormozi-pop') {
        const lastWord = displayWords[displayWords.length - 1];
        const escLast = lastWord.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
        const highlighted = flatLine.replace(
          new RegExp(escLast + '$'),
          preset.accentTag + lastWord + preset.resetTag,
        );
        assText = '{\\fscx108\\fscy108\\t(0,90,\\fscx100\\fscy100)}' + highlighted;
      } else {
        assText = flatLine;
      }
    }

    dialogues.push(
      'Dialogue: 0,' +
        formatAssTime(chunk.start) +
        ',' +
        formatAssTime(chunk.end) +
        ',Kinetic,,0,0,0,,' +
        assText,
    );

    cueMetrics.push({
      index: idx + 1,
      start: Math.round(chunk.start * 100) / 100,
      end: Math.round(chunk.end * 100) / 100,
      text: plainText,
      wordCount: chunk.words.length,
      cps,
    });
  }

  const assLines = [
    '[Script Info]',
    'Title: Kinetic Captions (' + styleKey + ')',
    'ScriptType: v4.00+',
    'PlayResX: ' + width,
    'PlayResY: ' + height,
    'WrapStyle: 2',
    'ScaledBorderAndShadow: yes',
    '',
    '[V4+ Styles]',
    'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
    'Style: Kinetic,' +
      [
        preset.fontName,
        preset.fontSize,
        preset.primaryColour,
        preset.secondaryColour,
        preset.outlineColour,
        preset.backColour,
        preset.bold,
        0,
        0,
        0,
        100,
        100,
        1,
        0,
        preset.borderStyle,
        preset.outline,
        preset.shadow,
        2,
        marginLeft,
        marginRight,
        marginBottom,
        1,
      ].join(','),
    '',
    '[Events]',
    'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text',
    ...dialogues,
    '',
  ];
  const assContent = assLines.join('\n');

  const renderSh = [
    '#!/usr/bin/env bash',
    'set -euo pipefail',
    '# 9:16 crop + kinetic ASS burn-in + -14 LUFS loudness normalization',
    'INPUT="${1:-' + sourceVideo + '}"',
    'OUTPUT="${2:-' + outputVideo + '}"',
    'ffmpeg -y -i "$INPUT" \\',
    '  -vf "scale=' + width + ':' + height + ':force_original_aspect_ratio=increase,crop=' + width + ':' + height + ',ass=captions.ass" \\',
    '  -af "loudnorm=I=-14:TP=-1.5:LRA=11" \\',
    '  -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p \\',
    '  -c:a aac -b:a 192k -movflags +faststart "$OUTPUT"',
    '',
  ].join('\n');

  const BT = String.fromCharCode(96);
  const renderPs1 = [
    'param(',
    '  [string]$InputFile = "' + sourceVideo + '",',
    '  [string]$OutputFile = "' + outputVideo + '"',
    ')',
    '$ErrorActionPreference = "Stop"',
    'ffmpeg -y -i $InputFile ' + BT,
    '  -vf "scale=' + width + ':' + height + ':force_original_aspect_ratio=increase,crop=' + width + ':' + height + ',ass=captions.ass" ' + BT,
    '  -af "loudnorm=I=-14:TP=-1.5:LRA=11" ' + BT,
    '  -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p ' + BT,
    '  -c:a aac -b:a 192k -movflags +faststart $OutputFile',
    '',
  ].join('\n');

  const verdict =
    safeZoneViolations.length > 0
      ? 'SAFE_ZONE_VIOLATION'
      : warnings.length > 0
        ? 'REVIEW_CPS_SPEED'
        : chunks.length > 0
          ? 'READY_TO_RENDER'
          : 'EMPTY_INPUT';

  return {
    verdict,
    style: styleKey,
    resolution: width + 'x' + height,
    safeZonePass: safeZoneViolations.length === 0,
    safeZoneViolations,
    totalWords: rawWords.length,
    totalCues: chunks.length,
    maxCps,
    warnings,
    margins: { left: marginLeft, right: marginRight, bottom: marginBottom },
    cues: cueMetrics,
    assContent,
    renderSh,
    renderPs1,
  };
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  if (!args.input) {
    console.error('Usage: node scripts/kinetic-captions-builder.js --input <captions.json> [--style hormozi-pop|karaoke-kf|highlight-pill] [--out-dir ./kinetic-captions-output]');
    process.exit(1);
  }
  const input = JSON.parse(fs.readFileSync(path.resolve(args.input), 'utf8'));
  if (args.style) input.style = args.style;
  const result = buildKineticCaptions(input);

  if (args.outDir) {
    const dir = path.resolve(args.outDir);
    fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, 'captions.ass'), result.assContent, 'utf8');
    fs.writeFileSync(path.join(dir, 'render-short.sh'), result.renderSh, { mode: 0o755 });
    fs.writeFileSync(path.join(dir, 'render-short.ps1'), result.renderPs1, 'utf8');
    const summary = { ...result };
    delete summary.assContent;
    delete summary.renderSh;
    delete summary.renderPs1;
    fs.writeFileSync(path.join(dir, 'caption-qa-report.json'), JSON.stringify(summary, null, 2) + '\n', 'utf8');
  }

  const out = { ...result };
  delete out.assContent;
  delete out.renderSh;
  delete out.renderPs1;
  console.log(JSON.stringify(out, null, 2));
}

const isDirect = process.argv[1] && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url));
if (isDirect) main();
