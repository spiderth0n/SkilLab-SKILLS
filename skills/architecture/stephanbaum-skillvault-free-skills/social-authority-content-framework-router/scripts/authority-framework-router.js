#!/usr/bin/env node
'use strict';

const fs = require('node:fs');
const path = require('node:path');

const BT = String.fromCharCode(96);

const FRAMEWORKS = {
  AIDA: {
    name: 'AIDA',
    expansion: 'Attention - Interest - Desire - Action',
    bestFor: 'Direct-response promos, launches, lead-magnet posts',
    beats: [
      { key: 'Attention', cue: 'Bold pattern-interrupt opening line', regex: /\b(stop|why|most|don'?t|secret|mistake|attention|here'?s\s+how|\d+%?)\b/i },
      { key: 'Interest', cue: 'Relatable problem or surprising fact', regex: /\b(because|turns\s+out|noticed|problem|every\s+day|data|stat|fact|research|spent)\b/i },
      { key: 'Desire', cue: 'Tangible transformation or outcome picture', regex: /\b(imagine|get|gain|save|double|faster|without|grow|revenue|result|outcome|transform)\b/i },
      { key: 'Action', cue: 'Clear single CTA', regex: /\b(comment|dm|click|grab|download|try|start|book|follow|link|reply|read|save\s+this)\b/i },
    ],
  },
  STAR: {
    name: 'STAR',
    expansion: 'Situation - Task - Action - Result',
    bestFor: 'Client case studies, personal wins, career lessons',
    beats: [
      { key: 'Situation', cue: 'Specific starting context', regex: /\b(last\s+year|in\s+20\d\d|when\s+we|client|company|team|started|before|situation|was\s+stuck)\b/i },
      { key: 'Task', cue: 'Clear goal or constraint to solve', regex: /\b(needed\s+to|goal\s+was|challenge|task|had\s+to|target|deadline|problem\s+was|objective)\b/i },
      { key: 'Action', cue: 'Exact steps executed', regex: /\b(built|launched|cut|rewrote|changed|implemented|ran|tested|switched|created|shipped|we\s+fixed)\b/i },
      { key: 'Result', cue: 'Measurable before/after outcome', regex: /(\b\d+(?:\.\d+)?%|\$\d[\d,]*|\b\d+x\b|\bresult(?:s|ed)?\b|\bincreased\b|\bdropped\b|\bgrew\b)/i },
    ],
  },
  FAB: {
    name: 'FAB',
    expansion: 'Features - Advantages - Benefits',
    bestFor: 'Product updates, SaaS reveals, feature teardowns',
    beats: [
      { key: 'Feature', cue: 'What the product/tool literally has', regex: /\b(feature|includes?|built[- ]in|ships?\s+with|new|supports?|exports?|mode|dashboard|scanner|engine|button)\b/i },
      { key: 'Advantage', cue: 'Why it beats the old way', regex: /\b(faster\s+than|unlike|instead\s+of|without|replaces?|automatically|zero\s+manual|saves?\s+\d+|compared\s+to|advantage)\b/i },
      { key: 'Benefit', cue: 'Real human or business payoff', regex: /\b(so\s+you\s+can|means\s+you|peace\s+of\s+mind|more\s+revenue|ship\s+faster|fewer\s+errors|close\s+more|benefit|your\s+team)\b/i },
      { key: 'Proof', cue: 'Quick example or metric validating the payoff', regex: /(\b\d+(?:\.\d+)?%|\$\d[\d,]*|\b\d+\s*(?:min|mins|hr|hrs|days?|seconds?)\b|\bexample\b|\bfor\s+instance\b)/i },
    ],
  },
  HERO: {
    name: 'HERO',
    expansion: 'Hook - Explanation - Result - Offer',
    bestFor: 'Authority posts that teach and pitch an offer naturally',
    beats: [
      { key: 'Hook', cue: 'Sharp claim stopping the scroll', regex: /\b(how\s+i|why\s+most|stopped|cut|turned|built|unpopular|truth|never|always|\d+)\b/i },
      { key: 'Explanation', cue: 'Step-by-step teaching or mechanism', regex: /\b(step|here'?s\s+why|because|first|second|framework|method|process|works\s+by|the\s+shift)\b/i },
      { key: 'Result', cue: 'Concrete win proving the lesson works', regex: /(\b\d+(?:\.\d+)?%|\$\d[\d,]*|\b\d+x\b|\bresult\b|\boutcome\b|\bwin\b|\bpaid\b|\bbooked\b)/i },
      { key: 'Offer', cue: 'Clear value invitation or soft pitch', regex: /\b(if\s+you\s+want|dm\s+me|grab|comment|free\s+guide|template|audit|book|link\s+in|offer|workshop|toolkit)\b/i },
    ],
  },
  SCQA: {
    name: 'SCQA',
    expansion: 'Situation - Complication - Question - Answer',
    bestFor: 'Executive thought leadership, strategy, LinkedIn carousels',
    beats: [
      { key: 'Situation', cue: 'Shared baseline reality everyone agrees on', regex: /\b(today|every|most\s+teams|traditionally|companies|situation|baseline|historically|we\s+all|typically)\b/i },
      { key: 'Complication', cue: 'What broke or shifted', regex: /\b(but|however|problem\s+is|complication|changed|broke|until|except|challenge|gap|suddenly|now)\b/i },
      { key: 'Question', cue: 'Sharp central question', regex: /(\?|\bhow\s+do\b|\bwhat\s+should\b|\bwhy\s+is\b|\bquestion\b)/i },
      { key: 'Answer', cue: 'Crisp thesis or actionable answer', regex: /\b(answer|solution|fix|play|strategy|focus\s+on|do\s+this|recommend|start\s+by|key\s+is|the\s+move)\b/i },
    ],
  },
  HEAR: {
    name: 'HEAR',
    expansion: 'Hook - Example - Analysis - Recommendation',
    bestFor: 'Teardowns, news reactions, sharp tactical advice',
    beats: [
      { key: 'Hook', cue: 'High-signal opener calling out the trend', regex: /\b(just|saw|trend|everyone|stop|big\s+shift|wild|crazy|most\s+brands|teardown|look\s+at)\b/i },
      { key: 'Example', cue: 'Named real example or case', regex: /\b(for\s+example|e\.g\.|case|brand|look\s+at|take\s+[a-z]|apple|stripe|airbnb|nike|one\s+founder|screenshot)\b/i },
      { key: 'Analysis', cue: 'Why it actually worked or failed', regex: /\b(why\s+this\s+works|notice|analysis|means|signals?|lesson|underlying|because|pattern|real\s+reason)\b/i },
      { key: 'Recommendation', cue: 'Actionable move reader can copy today', regex: /\b(do\s+this|recommend|try|apply|next\s+time|steal|copy|use\s+this|your\s+move|action)\b/i },
    ],
  },
};

const SLOP_PHRASES = [
  "in today's fast-paced world",
  'in todays fast-paced world',
  'game-changer',
  'game changer',
  'unlock your potential',
  'delve into',
  'testament to',
  'ever-evolving landscape',
  'rapidly evolving landscape',
  'at the end of the day',
  'synergy',
  'revolutionize your',
];

const FOLD_LIMITS = {
  linkedin: { type: 'chars', limit: 210, label: 'LinkedIn see-more fold' },
  instagram: { type: 'chars', limit: 125, label: 'Instagram caption fold' },
  x: { type: 'chars', limit: 280, label: 'X single-post limit' },
  shorts: { type: 'words', limit: 18, label: 'Shorts 3-second spoken hook' },
  newsletter: { type: 'chars', limit: 90, label: 'Email subject + preview' },
};

function parseArgs(argv) {
  const args = { input: null, framework: null, outDir: './framework-router-output' };
  for (let i = 2; i < argv.length; i += 1) {
    if (argv[i] === '--input' && argv[i + 1]) args.input = argv[++i];
    else if (argv[i] === '--framework' && argv[i + 1]) args.framework = argv[++i].toUpperCase();
    else if (argv[i] === '--out-dir' && argv[i + 1]) args.outDir = argv[++i];
    else if (argv[i] === '--help' || argv[i] === '-h') {
      console.log('Usage: node authority-framework-router.js --input <post.json|draft.txt> [--framework AIDA|STAR|FAB|HERO|SCQA|HEAR] --out-dir ./framework-router-output');
      process.exit(0);
    }
  }
  return args;
}

function clamp(n, min = 0, max = 100) {
  const v = Number(n);
  if (!Number.isFinite(v)) return min;
  return Math.max(min, Math.min(max, v));
}

function csvCell(val) {
  const s = val === null || val === undefined ? '' : String(val);
  if (/[",\r\n]/.test(s)) return '"' + s.replace(/"/g, '""') + '"';
  return s;
}

function scoreRouting(data) {
  const goal = String(data.goal || '').toLowerCase();
  const proof = String(data.proofType || '').toLowerCase();
  const platform = String(data.platform || 'linkedin').toLowerCase();
  const hasOffer = Boolean(data.hasOffer);

  const pts = { AIDA: 50, STAR: 50, FAB: 50, HERO: 50, SCQA: 50, HEAR: 50 };

  if (/launch|promo|convert|lead|sell|sign/.test(goal)) { pts.AIDA += 35; pts.HERO += 20; }
  if (/story|case|win|journey|credibility/.test(goal) || /case|story|client/.test(proof)) { pts.STAR += 40; }
  if (/feature|product|update|saas|launch/.test(goal) || /demo|spec|feature/.test(proof)) { pts.FAB += 40; }
  if (/educate|teach|authority|offer|sell/.test(goal) && hasOffer) { pts.HERO += 42; }
  if (/strategy|thought|executive|analysis|opinion|carousel/.test(goal) || /data|research|insight/.test(proof)) { pts.SCQA += 36; }
  if (/teardown|news|react|commentary|breakdown|tactic/.test(goal) || /example|news|teardown/.test(proof)) { pts.HEAR += 42; }

  if (platform === 'linkedin') { pts.SCQA += 8; pts.STAR += 6; }
  if (platform === 'instagram') { pts.HERO += 6; pts.AIDA += 6; }
  if (platform === 'x') { pts.HEAR += 8; pts.AIDA += 4; }
  if (platform === 'shorts') { pts.HEAR += 10; pts.AIDA += 6; }

  if (hasOffer) { pts.HERO += 12; pts.AIDA += 10; }

  return Object.entries(pts)
    .map(([key, score]) => ({ framework: key, fitScore: Math.round(clamp(score)) }))
    .sort((a, b) => b.fitScore - a.fitScore);
}

function analyzeDraft(data, forcedFramework) {
  const draft = String(data.draft || '').trim();
  const platform = String(data.platform || 'linkedin').toLowerCase();
  const foldSpec = FOLD_LIMITS[platform] || FOLD_LIMITS.linkedin;
  const routing = scoreRouting(data);
  const naturalBest = routing[0].framework;
  const chosenKey = forcedFramework && FRAMEWORKS[forcedFramework] ? forcedFramework : naturalBest;
  const fw = FRAMEWORKS[chosenKey];

  const beatResults = fw.beats.map((b) => {
    const present = b.regex.test(draft);
    return { beat: b.key, present, cue: b.cue };
  });
  const beatsHit = beatResults.filter((b) => b.present).length;
  const missingBeats = beatResults.filter((b) => !b.present);

  const lower = draft.toLowerCase();
  const slopFound = SLOP_PHRASES.filter((p) => lower.includes(p));

  const lines = draft.split(/\r?\n/).map((l) => l.trim()).filter(Boolean);
  const firstBlock = lines[0] || '';
  const firstLen = foldSpec.type === 'words'
    ? firstBlock.split(/\s+/).filter(Boolean).length
    : firstBlock.length;
  const foldOk = firstBlock.length > 0 && firstLen <= foldSpec.limit;

  const paragraphs = draft.split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean);
  const denseParagraphs = paragraphs.filter((p) => p.split(/\s+/).filter(Boolean).length > 45).length;

  let score = Math.round((beatsHit / 4) * 65);
  if (foldOk) score += 20;
  else if (firstBlock.length > 0) score += 5;
  if (denseParagraphs === 0) score += 15;
  score -= slopFound.length * 14;
  score = Math.round(clamp(score));

  let verdict = 'AUTHORITY_POST_READY';
  if (score < 55 || missingBeats.length >= 2 || slopFound.length >= 3) {
    verdict = 'GENERIC_DRAFT_REBUILD';
  } else if (score < 82 || missingBeats.length === 1 || slopFound.length > 0 || !foldOk || denseParagraphs > 0) {
    verdict = 'MISSING_BEATS_REVISE';
  }

  const comparison = routing.map((r) => {
    const def = FRAMEWORKS[r.framework];
    return {
      framework: r.framework,
      fitScore: r.fitScore,
      expansion: def.expansion,
      bestFor: def.bestFor,
      outline: def.beats.map((b) => b.key + ': ' + b.cue).join(' | '),
    };
  });

  return {
    topic: data.topic || 'Authority Post Draft',
    platform,
    naturalRecommended: naturalBest,
    activeFramework: chosenKey,
    overrideApplied: Boolean(forcedFramework && FRAMEWORKS[forcedFramework]),
    expansion: fw.expansion,
    verdict,
    score,
    beatsHit,
    totalBeats: 4,
    beatResults,
    missingBeats: missingBeats.map((m) => m.beat),
    foldCheck: {
      rule: foldSpec.label,
      unit: foldSpec.type,
      limit: foldSpec.limit,
      actual: firstLen,
      passed: foldOk,
    },
    denseParagraphs,
    slopFound,
    comparison,
  };
}

function writeOutputs(outDir, audit) {
  fs.mkdirSync(outDir, { recursive: true });
  fs.writeFileSync(path.join(outDir, 'framework-audit.json'), JSON.stringify(audit, null, 2), 'utf8');

  const rows = [
    ['Framework', 'Fit Score', 'Expansion', 'Best For', '4-Beat Outline'].map(csvCell).join(','),
    ...audit.comparison.map((c) => [c.framework, c.fitScore, c.expansion, c.bestFor, c.outline].map(csvCell).join(',')),
  ];
  fs.writeFileSync(path.join(outDir, 'framework-comparison.csv'), rows.join('\n') + '\n', 'utf8');

  const md = [
    '# Social Authority Framework Brief',
    '',
    BT + audit.verdict + ' | ACTIVE: ' + audit.activeFramework + (audit.overrideApplied ? ' (override; natural=' + audit.naturalRecommended + ')' : '') + ' | SCORE: ' + audit.score + '/100 | BEATS: ' + audit.beatsHit + '/4 | SLOP: ' + audit.slopFound.length + BT,
    '',
    '**Structure:** ' + audit.expansion,
    '',
    '## Beat Completeness',
    ...audit.beatResults.map((b) => '- [' + (b.present ? 'PASS' : 'MISSING') + '] **' + b.beat + '** — ' + b.cue),
    '',
    '## Fold & Readability Check',
    '- **' + audit.foldCheck.rule + ':** ' + audit.foldCheck.actual + '/' + audit.foldCheck.limit + ' ' + audit.foldCheck.unit + ' (' + (audit.foldCheck.passed ? 'PASS' : 'OVER_FOLD') + ')',
    '- **Dense paragraphs (>45 words):** ' + audit.denseParagraphs,
    '- **AI-slop cliches:** ' + (audit.slopFound.length ? audit.slopFound.join(', ') : 'None'),
  ];
  fs.writeFileSync(path.join(outDir, 'authority-post-brief.md'), md.join('\n') + '\n', 'utf8');
}

function main() {
  const args = parseArgs(process.argv);
  if (!args.input) {
    console.error('Error: --input <post.json|draft.txt> is required.');
    process.exit(1);
  }
  const resolved = path.resolve(args.input);
  const raw = fs.readFileSync(resolved, 'utf8');
  const data = /\.txt$/i.test(resolved) ? { topic: path.basename(resolved), platform: 'linkedin', draft: raw } : JSON.parse(raw);
  const audit = analyzeDraft(data, args.framework);
  writeOutputs(path.resolve(args.outDir), audit);

  console.log(
    audit.verdict +
      ' | BEST: ' + audit.activeFramework +
      ' | SCORE: ' + audit.score + '/100' +
      ' | BEATS: ' + audit.beatsHit + '/4' +
      ' | SLOP: ' + audit.slopFound.length,
  );
}

main();
