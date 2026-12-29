#!/usr/bin/env node
/**
 * academic-prose-auditor.js — Zero-dependency academic prose clarity & invariant auditor.
 * Runs completely offline ($0.00) on Node >= 20.
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const SECTION_PASSIVE_CEILING = {
  abstract: 30,
  introduction: 25,
  methods: 55,
  results: 40,
  discussion: 25,
  general: 25,
};

const NOMINALIZATIONS = [
  { rx: /\bconduct(?:s|ed|ing)?\s+an?\s+analysis\s+of\b/gi, label: 'conduct an analysis of', fix: 'analyze' },
  { rx: /\bperform(?:s|ed|ing)?\s+an?\s+evaluation\s+of\b/gi, label: 'perform an evaluation of', fix: 'evaluate' },
  { rx: /\bmake(?:s|ing)?\s+a\s+determination\s+(?:of|that|whether)\b/gi, label: 'make a determination', fix: 'determine' },
  { rx: /\bmade\s+a\s+determination\s+(?:of|that|whether)\b/gi, label: 'made a determination', fix: 'determined' },
  { rx: /\bmake(?:s|ing)?\s+a\s+decision\b/gi, label: 'make a decision', fix: 'decide' },
  { rx: /\bmade\s+a\s+decision\b/gi, label: 'made a decision', fix: 'decided' },
  { rx: /\breach(?:es|ed|ing)?\s+a\s+conclusion\b/gi, label: 'reach a conclusion', fix: 'conclude' },
  { rx: /\bgive(?:s|ing)?\s+consideration\s+to\b/gi, label: 'give consideration to', fix: 'consider' },
  { rx: /\bprovide(?:s|d|ing)?\s+an?\s+explanation\s+(?:of|for)\b/gi, label: 'provide an explanation of', fix: 'explain' },
  { rx: /\bthe\s+utilization\s+of\b/gi, label: 'the utilization of', fix: 'using / use of' },
  { rx: /\butiliz(?:e|es|ed|ing|ation)\b/gi, label: 'utilize/utilization', fix: 'use' },
  { rx: /\bthe\s+implementation\s+of\b/gi, label: 'the implementation of', fix: 'implementing' },
  { rx: /\bthe\s+facilitation\s+of\b/gi, label: 'the facilitation of', fix: 'facilitating' },
  { rx: /\bthe\s+investigation\s+of\b/gi, label: 'the investigation of', fix: 'investigating' },
  { rx: /\bthe\s+determination\s+of\b/gi, label: 'the determination of', fix: 'determining' },
  { rx: /\bthe\s+examination\s+of\b/gi, label: 'the examination of', fix: 'examining' },
  { rx: /\bthe\s+establishment\s+of\b/gi, label: 'the establishment of', fix: 'establishing' },
  { rx: /\bthe\s+identification\s+of\b/gi, label: 'the identification of', fix: 'identifying' },
  { rx: /\bthe\s+demonstration\s+of\b/gi, label: 'the demonstration of', fix: 'demonstrating' },
  { rx: /\bthe\s+achievement\s+of\b/gi, label: 'the achievement of', fix: 'achieving' },
  { rx: /\bthe\s+enhancement\s+of\b/gi, label: 'the enhancement of', fix: 'enhancing / improving' },
  { rx: /\bthe\s+measurement\s+of\b/gi, label: 'the measurement of', fix: 'measuring' },
  { rx: /\bthe\s+reduction\s+of\b/gi, label: 'the reduction of', fix: 'reducing' },
  { rx: /\bhas\s+the\s+ability\s+to\b/gi, label: 'has the ability to', fix: 'can' },
  { rx: /\bhave\s+the\s+capability\s+to\b/gi, label: 'have the capability to', fix: 'can' },
];

const THROAT_CLEARERS = [
  { rx: /\bit\s+is\s+important\s+to\s+note\s+that\b/gi, label: 'It is important to note that', fix: '(delete opener)' },
  { rx: /\bit\s+is\s+worth\s+noting\s+that\b/gi, label: 'It is worth noting that', fix: '(delete opener)' },
  { rx: /\bit\s+should\s+be\s+noted\s+that\b/gi, label: 'It should be noted that', fix: '(delete opener)' },
  { rx: /\bit\s+can\s+be\s+observed\s+that\b/gi, label: 'It can be observed that', fix: '(state finding directly)' },
  { rx: /\bit\s+is\s+well\s+established\s+that\b/gi, label: 'It is well established that', fix: '(cite primary studies directly)' },
  { rx: /\bthere\s+(?:is|are)\s+(?:several|numerous|many|various)\s+[a-z]+\s+that\b/gi, label: 'There are several/many X that', fix: '(lead with the concrete subject)' },
  { rx: /\bthere\s+exists?\s+a\s+need\s+to\b/gi, label: 'There exists a need to', fix: 'We must / Studies should' },
  { rx: /\bneedless\s+to\s+say\b/gi, label: 'Needless to say', fix: '(delete)' },
];

const STACKED_HEDGES = [
  { rx: /\b(?:could|may|might)\s+(?:potentially|possibly|arguably|conceivably)(?:\s+be)?\b/gi, label: 'modal + redundant hedge', fix: 'use one calibrated verb (e.g. may / suggests)' },
  { rx: /\b(?:appears?|seems?)\s+to\s+(?:potentially|possibly|arguably)\b/gi, label: 'appears/seems + redundant hedge', fix: 'appears to / suggests' },
  { rx: /\b(?:potentially|possibly)\s+(?:suggests?|indicates?|implies?)\b/gi, label: 'redundant adverb before hedging verb', fix: 'suggests / indicates' },
  { rx: /\bsomewhat\s+likely\s+to\s+potentially\b/gi, label: 'triple hedge stack', fix: 'may' },
];

const VAGUE_QUANTIFIERS = [
  { rx: /\bvery\s+significant(?:ly)?\b/gi, label: 'very significant(ly)', fix: 'report exact effect size and p-value' },
  { rx: /\ba\s+lot\s+of\b/gi, label: 'a lot of', fix: 'specify count/percentage or use substantial/many' },
  { rx: /\bhuge\s+(?:impact|effect|amount|increase|decrease)\b/gi, label: 'huge impact/effect', fix: 'quantify exact magnitude' },
  { rx: /\bnumerous\s+studies\b/gi, label: 'numerous studies', fix: 'name exact studies or count' },
];

const WORDY_FILLERS = [
  { rx: /\bdue\s+to\s+the\s+fact\s+that\b/gi, label: 'due to the fact that', fix: 'because' },
  { rx: /\bowing\s+to\s+the\s+fact\s+that\b/gi, label: 'owing to the fact that', fix: 'because' },
  { rx: /\bin\s+order\s+to\b/gi, label: 'in order to', fix: 'to' },
  { rx: /\ba\s+large\s+number\s+of\b/gi, label: 'a large number of', fix: 'many' },
  { rx: /\bin\s+the\s+event\s+that\b/gi, label: 'in the event that', fix: 'if' },
  { rx: /\bprior\s+to\b/gi, label: 'prior to', fix: 'before' },
  { rx: /\bsubsequent\s+to\b/gi, label: 'subsequent to', fix: 'after' },
  { rx: /\bwith\s+regard\s+to\b/gi, label: 'with regard to', fix: 'regarding' },
  { rx: /\bin\s+close\s+proximity\s+to\b/gi, label: 'in close proximity to', fix: 'near' },
  { rx: /\bat\s+this\s+point\s+in\s+time\b/gi, label: 'at this point in time', fix: 'now / currently' },
  { rx: /\bfor\s+the\s+purpose\s+of\b/gi, label: 'for the purpose of', fix: 'to / for' },
  { rx: /\bwith\s+the\s+exception\s+of\b/gi, label: 'with the exception of', fix: 'except' },
  { rx: /\bin\s+spite\s+of\s+the\s+fact\s+that\b/gi, label: 'in spite of the fact that', fix: 'although' },
  { rx: /\bby\s+means\s+of\b/gi, label: 'by means of', fix: 'by / via' },
  { rx: /\bin\s+the\s+process\s+of\b/gi, label: 'in the process of', fix: '(use direct verb)' },
  { rx: /\ba\s+majority\s+of\b/gi, label: 'a majority of', fix: 'most' },
];

const CONTRACTIONS_RX = /\b(?:don't|doesn't|didn't|isn't|aren't|wasn't|weren't|can't|couldn't|won't|wouldn't|shouldn't|hasn't|haven't|hadn't|it's|that's|there's|we're|they're|you're|we've|they've)\b/gi;

const ABBREV_DOT = '<<DOT>>';

export function splitScholarlySentences(text) {
  let masked = String(text || '');
  // Protect decimals
  masked = masked.replace(/(\d)\.(\d)/g, `$1${ABBREV_DOT}$2`);
  // Protect common scholarly abbreviations (including multi-dot ones)
  const abbrevs = [
    /\bet\s+al\./gi,
    /\be\.g\./gi,
    /\bi\.e\./gi,
    /\bU\.S\.(?:A\.)?/g,
    /\bU\.K\./g,
    /\bPh\.D\./g,
    /\b(?:Fig|Figs|Tab|Eq|Eqs|Sec|Ch|Dr|Prof|Mr|Mrs|Ms|St|vs|cf|ca|approx|pp|vol|no|eds|ed|Jan|Feb|Mar|Apr|Aug|Sept|Sep|Oct|Nov|Dec)\./gi,
  ];
  for (const rx of abbrevs) {
    masked = masked.replace(rx, (m) => m.replace(/\./g, ABBREV_DOT));
  }
  // Protect single uppercase middle initials (e.g., "J. Smith")
  masked = masked.replace(/\b([A-Z])\.(?=\s+[A-Z])/g, `$1${ABBREV_DOT}`);

  return masked
    .split(/(?<=[.!?])\s+(?=[A-Z(“"$\[])/)
    .map((s) => s.replace(new RegExp(ABBREV_DOT, 'g'), '.').trim())
    .filter((s) => s.length > 0 && /[A-Za-z0-9]/.test(s));
}

function stripQuotedSpans(text) {
  return String(text || '').replace(/["“][^"”]{1,500}["”]/g, ' ');
}

function detectPassiveVoice(sentence) {
  const rx = /\b(?:is|are|was|were|be|been|being)\s+(?:\w+ly\s+)?([a-z]{3,}(?:ed|en|wn|pt|lt|nt|ft|un))\b/gi;
  const nonPassive = new Set(['been', 'often', 'even', 'open', 'given_no', 'within', 'between', 'when', 'then']);
  let match;
  while ((match = rx.exec(sentence)) !== null) {
    const word = match[1].toLowerCase();
    if (!nonPassive.has(word)) return true;
  }
  return false;
}

function detectLongSubjectVerbGap(sentence) {
  const words = sentence.split(/\s+/).filter(Boolean);
  // Check parenthetical or comma-bracketed interrupting clause between subject and verb
  const interrupted = /^([A-Z][^,]{2,45}),([^,]{20,260}),\s+(?:is|are|was|were|has|have|had|can|may|might|shows?|demonstrates?|suggests?|indicates?|finds?|reduces?|increases?|affects?|remains?|produces?)\b/i.exec(sentence);
  if (interrupted) {
    const gapWords = interrupted[2].trim().split(/\s+/).length;
    if (gapWords >= 12) return { gapWords, sentencePreview: sentence.slice(0, 90) };
  }
  if (words.length >= 42) {
    return { gapWords: words.length, sentencePreview: sentence.slice(0, 90) };
  }
  return null;
}

function scanPatterns(text, patterns, category, penaltyPerHit, penaltyCap, issues) {
  let count = 0;
  for (const p of patterns) {
    const matches = text.match(p.rx) || [];
    if (matches.length > 0) {
      count += matches.length;
      issues.push({
        category,
        phrase: p.label,
        count: matches.length,
        suggestion: p.fix,
        severity: category === 'nominalization' || category === 'stacked_hedge' ? 'MEDIUM' : 'LOW',
      });
    }
  }
  return Math.min(penaltyCap, count * penaltyPerHit);
}

function normalizeToken(t) {
  return t.replace(/\s+/g, ' ').replace(/[–—−]/g, '-').trim();
}

export function extractProtectedTokens(text) {
  const src = String(text || '');
  const tokens = {
    citations: [],
    stats: [],
    dois: [],
    latex: [],
    quotes: [],
  };

  // LaTeX inline & display math ($...$, $$...$$)
  for (const m of src.matchAll(/\$\$[\s\S]+?\$\$|\$[^$\n]+?\$/g)) {
    tokens.latex.push(normalizeToken(m[0]));
  }
  const withoutLatex = src.replace(/\$\$[\s\S]+?\$\$|\$[^$\n]+?\$/g, ' ');

  // DOIs
  for (const m of withoutLatex.matchAll(/\b10\.\d{4,9}\/[^\s;,)]+/gi)) {
    tokens.dois.push(normalizeToken(m[0]).replace(/[.)]+$/, ''));
  }

  // Verbatim quotes (curly or straight, >= 4 words so scare quotes stay flexible if needed)
  for (const m of withoutLatex.matchAll(/["“]([^"”]{10,600})["”]/g)) {
    tokens.quotes.push(normalizeToken(m[1]));
  }

  // Parenthetical author-year citations (Unicode surname-safe)
  const citeParenRx = /\(([\p{L}][\p{L}'’\-]+(?:\s+(?:et\s+al\.|(?:&|and)\s+[\p{L}][\p{L}'’\-]+))?,\s*(?:\d{4}[a-z]?)(?:,\s*(?:pp?\.|para\.|sec\.|§)\s*\d+(?:[-–]\d+)?)?(?:\s*;\s*[\p{L}][\p{L}'’\-]+(?:\s+(?:et\s+al\.|(?:&|and)\s+[\p{L}][\p{L}'’\-]+))?,\s*\d{4}[a-z]?)*)\)/gu;
  for (const m of withoutLatex.matchAll(citeParenRx)) {
    tokens.citations.push(normalizeToken(m[1]));
  }

  // Narrative citations: e.g. Smith et al. (2024) or Müller & García (2022)
  const citeNarrRx = /([\p{L}][\p{L}'’\-]+(?:\s+et\s+al\.|\s+(?:&|and)\s+[\p{L}][\p{L}'’\-]+)?\s*\(\d{4}[a-z]?(?:,\s*(?:pp?\.|para\.|sec\.|§)\s*\d+(?:[-–]\d+)?)?\))/gu;
  for (const m of withoutLatex.matchAll(citeNarrRx)) {
    tokens.citations.push(normalizeToken(m[1]));
  }

  // Bracketed numeric citations [12], [1-3], [1, 4]
  for (const m of withoutLatex.matchAll(/\[(\d+(?:\s*[-–,]\s*\d+)*)\]/g)) {
    tokens.citations.push(`[${normalizeToken(m[1])}]`);
  }

  // Statistical expressions & percentages (clinical, econometrics, ML)
  const statPatterns = [
    /\b(?:OR|RR|HR|SD|SE|IQR|MAE|RMSE|AUC|R²|R2|[pPtTzFrR])\s*[<=>≤≥]\s*[-−]?\d+(?:\.\d+)?/g,
    /\b[nN]\s*=\s*[\d,]+/g,
    /\b\d+(?:\.\d+)?%\s*CI\s*\[[^\]]+\]/gi,
    /\b\d+(?:\.\d+)?%/g,
    /\b[βχ²d]\s*=\s*[-−]?\d+(?:\.\d+)?/g,
  ];
  for (const rx of statPatterns) {
    for (const m of withoutLatex.matchAll(rx)) {
      tokens.stats.push(normalizeToken(m[0]));
    }
  }

  // Deduplicate while preserving counts via multiset arrays (sorted)
  for (const key of Object.keys(tokens)) {
    tokens[key].sort();
  }
  return tokens;
}

function multisetDiff(origArr, revArr) {
  const counts = new Map();
  for (const t of origArr) counts.set(t, (counts.get(t) || 0) + 1);
  const added = [];
  for (const t of revArr) {
    const c = counts.get(t) || 0;
    if (c > 0) counts.set(t, c - 1);
    else added.push(t);
  }
  const dropped = [];
  for (const [t, c] of counts.entries()) {
    for (let i = 0; i < c; i++) dropped.push(t);
  }
  return { dropped, added };
}

export function verifyInvariantPreservation(originalText, revisedText) {
  const orig = extractProtectedTokens(originalText);
  const rev = extractProtectedTokens(revisedText);
  const droppedTokens = [];
  const addedOrMutatedTokens = [];
  const byCategory = {};

  for (const cat of ['citations', 'stats', 'dois', 'latex', 'quotes']) {
    const diff = multisetDiff(orig[cat], rev[cat]);
    byCategory[cat] = {
      originalCount: orig[cat].length,
      revisedCount: rev[cat].length,
      dropped: diff.dropped,
      addedOrMutated: diff.added,
    };
    for (const d of diff.dropped) droppedTokens.push({ category: cat, token: d });
    for (const a of diff.added) addedOrMutatedTokens.push({ category: cat, token: a });
  }

  const passed = droppedTokens.length === 0 && addedOrMutatedTokens.length === 0;
  return {
    status: passed ? 'PASS' : 'FAIL',
    lockedTokenCount:
      orig.citations.length + orig.stats.length + orig.dois.length + orig.latex.length + orig.quotes.length,
    droppedTokens,
    addedOrMutatedTokens,
    byCategory,
  };
}

export function auditAcademicProse(input) {
  const text = String(input?.text || '').trim();
  if (!text) throw new Error('Input JSON must include a non-empty "text" field.');
  const rawSection = String(input?.section || 'general').toLowerCase();
  const section = Object.prototype.hasOwnProperty.call(SECTION_PASSIVE_CEILING, rawSection)
    ? rawSection
    : 'general';
  const passiveCeiling = SECTION_PASSIVE_CEILING[section];

  const unquoted = stripQuotedSpans(text);
  const sentences = splitScholarlySentences(text);
  const words = text.split(/\s+/).filter(Boolean);
  const wordCount = words.length;
  const sentenceCount = Math.max(1, sentences.length);
  const meanSentenceLength = Number((wordCount / sentenceCount).toFixed(1));

  const issues = [];
  let penalty = 0;

  penalty += scanPatterns(unquoted, NOMINALIZATIONS, 'nominalization', 5, 30, issues);
  penalty += scanPatterns(unquoted, THROAT_CLEARERS, 'throat_clearer', 6, 18, issues);
  penalty += scanPatterns(unquoted, STACKED_HEDGES, 'stacked_hedge', 6, 18, issues);
  penalty += scanPatterns(unquoted, VAGUE_QUANTIFIERS, 'vague_quantifier', 5, 15, issues);
  penalty += scanPatterns(unquoted, WORDY_FILLERS, 'wordy_filler', 4, 20, issues);

  // Contractions outside quotes
  const contractionMatches = unquoted.match(CONTRACTIONS_RX) || [];
  if (contractionMatches.length > 0) {
    penalty += Math.min(12, contractionMatches.length * 4);
    issues.push({
      category: 'contraction',
      phrase: [...new Set(contractionMatches.map((c) => c.toLowerCase()))].join(', '),
      count: contractionMatches.length,
      suggestion: 'expand contractions in formal scholarly prose (outside direct quotes)',
      severity: 'MEDIUM',
    });
  }

  // Passive voice calibrated to IMRaD section
  const unquotedSentences = splitScholarlySentences(unquoted);
  const passiveCount = unquotedSentences.filter(detectPassiveVoice).length;
  const passivePct = Number(((passiveCount / Math.max(1, unquotedSentences.length)) * 100).toFixed(1));
  if (passivePct > passiveCeiling) {
    const excess = Math.ceil((passivePct - passiveCeiling) / 10);
    penalty += Math.min(12, excess * 4);
    issues.push({
      category: 'passive_voice',
      phrase: `${passivePct}% passive (ceiling ${passiveCeiling}% for ${section})`,
      count: passiveCount,
      suggestion: 'convert unnecessary passives into clear actor-verb clauses',
      severity: passivePct > passiveCeiling + 20 ? 'HIGH' : 'MEDIUM',
    });
  }

  // Long subject-verb gaps / sprawling clauses
  const gapHits = unquotedSentences.map(detectLongSubjectVerbGap).filter(Boolean);
  if (gapHits.length > 0) {
    penalty += Math.min(12, gapHits.length * 4);
    issues.push({
      category: 'long_clause_or_sv_gap',
      phrase: `${gapHits.length} sentence(s) >= 42w or >= 12w subject-verb gap`,
      count: gapHits.length,
      suggestion: 'place the main verb closer to the subject or split into two crisp sentences',
      severity: 'MEDIUM',
    });
  }

  // Overlong mean sentence length
  if (meanSentenceLength > 34) {
    penalty += 6;
    issues.push({
      category: 'sentence_length',
      phrase: `Mean ${meanSentenceLength} words/sentence (target <= 34)`,
      count: 1,
      suggestion: 'mix concise 14-24 word sentences with complex findings',
      severity: 'LOW',
    });
  }

  const proseClarityScore = Math.max(0, Math.min(100, 100 - penalty));
  const invariantCheck =
    typeof input?.revisedText === 'string' && input.revisedText.trim().length > 0
      ? verifyInvariantPreservation(text, input.revisedText)
      : null;

  const revisedMetrics =
    typeof input?.revisedText === 'string' && input.revisedText.trim().length > 0
      ? auditAcademicProse({ text: input.revisedText, section })
      : null;

  let verdict = 'JOURNAL_READY';
  if (invariantCheck && invariantCheck.status === 'FAIL') {
    verdict = 'INVARIANT_BREACH';
  } else if (proseClarityScore < 60) {
    verdict = 'HEAVY_PROSE_BLOAT';
  } else if (proseClarityScore < 85) {
    verdict = 'REVISION_NEEDED';
  }

  const severityOrder = { HIGH: 0, MEDIUM: 1, LOW: 2 };
  const rankedIssues = [...issues].sort(
    (a, b) => (severityOrder[a.severity] ?? 3) - (severityOrder[b.severity] ?? 3) || b.count - a.count,
  );

  return {
    section,
    passiveCeilingPct: passiveCeiling,
    wordCount,
    sentenceCount,
    meanSentenceLength,
    passivePct,
    proseClarityScore,
    issueCount: rankedIssues.length,
    verdict,
    protectedTokensDetected: extractProtectedTokens(text),
    invariantCheck,
    ...(revisedMetrics
      ? {
          revisedScore: revisedMetrics.proseClarityScore,
          revisedVerdict:
            invariantCheck?.status === 'FAIL' ? 'INVARIANT_BREACH' : revisedMetrics.verdict,
          scoreDelta: revisedMetrics.proseClarityScore - proseClarityScore,
        }
      : {}),
    topFixes: rankedIssues.slice(0, 3),
    issues: rankedIssues,
  };
}

function csvCell(v) {
  const s = String(v ?? '').replace(/"/g, '""');
  return `"${s}"`;
}

function writeArtifacts(outDir, report) {
  fs.mkdirSync(outDir, { recursive: true });
  const invLine = report.invariantCheck
    ? `**Invariants:** ${report.invariantCheck.status} (${report.invariantCheck.lockedTokenCount} locked; ${report.invariantCheck.droppedTokens.length} dropped, ${report.invariantCheck.addedOrMutatedTokens.length} mutated)`
    : '**Invariants:** Original draft audited (pass revisedText to verify preservation)';

  const md = [
    '# Academic Prose Clarity Audit',
    '',
    `**VERDICT:** \`${report.verdict}\` | **Score:** ${report.proseClarityScore}/100 | **Section:** ${report.section}`,
    invLine,
    `**Metrics:** ${report.wordCount} words · ${report.sentenceCount} sentences · mean ${report.meanSentenceLength} w/sent · ${report.passivePct}% passive (ceiling ${report.passiveCeilingPct}%)`,
    '',
    '## Top 3 Fixes',
    ...(report.topFixes.length
      ? report.topFixes.map((f, i) => `${i + 1}. **${f.category}** (×${f.count}): \`${f.phrase}\` → ${f.suggestion}`)
      : ['- No major prose bloat detected.']),
    '',
  ].join('\n');

  const csvRows = [
    'category,severity,phrase,count,suggestion',
    ...report.issues.map((i) =>
      [csvCell(i.category), csvCell(i.severity), csvCell(i.phrase), csvCell(i.count), csvCell(i.suggestion)].join(','),
    ),
  ];

  fs.writeFileSync(path.join(outDir, 'prose-audit.md'), md, 'utf8');
  fs.writeFileSync(path.join(outDir, 'prose-issues.csv'), csvRows.join('\n'), 'utf8');
  fs.writeFileSync(path.join(outDir, 'prose-audit.json'), JSON.stringify(report, null, 2), 'utf8');
}

function parseCliArgs(argv) {
  const args = {};
  for (let i = 0; i < argv.length; i++) {
    const t = argv[i];
    if (t === '--help' || t === '-h') args.help = true;
    else if (t.startsWith('--')) {
      const k = t.slice(2);
      const next = argv[i + 1];
      if (next && !next.startsWith('--')) {
        args[k] = next;
        i++;
      } else {
        args[k] = true;
      }
    }
  }
  return args;
}

const isDirectRun =
  process.argv[1] && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url));

if (isDirectRun) {
  const args = parseCliArgs(process.argv.slice(2));
  if (args.help || !args.input) {
    console.log(
      'Usage: node scripts/academic-prose-auditor.js --input <file.json> [--section abstract|introduction|methods|results|discussion|general] [--out-dir <dir>]',
    );
    process.exit(args.help ? 0 : 1);
  }
  const raw = JSON.parse(fs.readFileSync(path.resolve(args.input), 'utf8'));
  if (args.section) raw.section = args.section;
  const report = auditAcademicProse(raw);
  if (args['out-dir']) writeArtifacts(path.resolve(args['out-dir']), report);
  console.log(JSON.stringify(report, null, 2));
}
