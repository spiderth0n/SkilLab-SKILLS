#!/usr/bin/env node
/**
 * ai-slop-humanizer-linter.js — Register-aware deterministic AI-slop & Human Voice Score linter.
 * Supports: auto | marketing | conversational | academic | technical.
 * Zero external dependencies. Runs offline ($0.00).
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const VALID_REGISTERS = new Set(['marketing', 'conversational', 'academic', 'technical']);

const UNIVERSAL_CLICHES = [
  { label: 'delve', pattern: '\\bdelv(?:e|es|ed|ing)\\b' },
  { label: 'tapestry', pattern: '\\btapestr(?:y|ies)\\b' },
  { label: 'testament', pattern: '\\btestament\\b' },
  { label: 'beacon', pattern: '\\bbeacon\\b' },
  { label: 'realm', pattern: '\\brealms?\\b' },
  { label: 'embark', pattern: '\\bembark(?:s|ed|ing)?\\b' },
  { label: 'cornerstone', pattern: '\\bcornerstones?\\b' },
  { label: 'myriad', pattern: '\\bmyriad\\b' },
  { label: 'plethora', pattern: '\\bplethora\\b' },
  { label: 'foster', pattern: '\\bfoster(?:s|ed|ing)?\\b' },
  { label: 'underscore', pattern: '\\bunderscor(?:e|es|ed|ing)\\b' },
  { label: 'pivotal', pattern: '\\bpivotal\\b' },
  { label: 'holistic', pattern: '\\bholistic\\b' },
  { label: 'paradigm shift', pattern: '\\bparadigm\\s+shifts?\\b' },
  { label: 'transformative', pattern: '\\btransformative\\b' },
  { label: 'seamless', pattern: '\\bseamless(?:ly)?\\b' },
  { label: 'cutting-edge', pattern: '\\bcutting[-\\s]edge\\b' },
  { label: 'game-changer', pattern: '\\bgame[-\\s]changers?\\b' },
  { label: 'elevate', pattern: '\\belevat(?:e|es|ed|ing)\\b' },
  { label: 'unleash', pattern: '\\bunleash(?:es|ed|ing)?\\b' },
  { label: 'unlock the power', pattern: '\\bunlock(?:s|ed|ing)?\\s+the\\s+power\\b' },
  { label: 'leverage', pattern: '\\bleverag(?:e|es|ed|ing)\\b' },
  { label: 'navigate the landscape', pattern: '\\bnavigat(?:e|es|ed|ing)\\s+the\\s+landscape\\b' },
  { label: 'synergy', pattern: '\\bsynerg(?:y|ies|istic)\\b' },
  { label: 'revolutionize', pattern: '\\brevolutioniz(?:e|es|ed|ing)\\b' },
  { label: 'empower', pattern: '\\bempower(?:s|ed|ing)?\\b' },
  { label: "it's important to note", pattern: "\\bit(?:'s|\\s+is)\\s+important\\s+to\\s+note\\b" },
  { label: 'it is worth noting', pattern: "\\bit(?:'s|\\s+is)\\s+worth\\s+noting\\b" },
  { label: "in today's fast-paced world", pattern: "\\bin\\s+today's\\s+fast[-\\s]paced\\s+world\\b" },
  { label: "in today's digital landscape", pattern: "\\bin\\s+today's\\s+digital\\s+landscape\\b" },
  { label: "let's dive in", pattern: "\\blet(?:'s|\\s+us)\\s+dive\\s+in\\b" },
  { label: 'at its core', pattern: '\\bat\\s+its\\s+core\\b' },
  { label: 'ultimately, the choice is yours', pattern: '\\bultimately,?\\s+the\\s+choice\\s+is\\s+yours\\b' },
  { label: 'not only ... but also', pattern: '\\bnot\\s+only\\b[^.!?]{1,120}\\bbut\\s+also\\b' },
];

const MARKETING_EXTRA_CLICHES = [
  { label: 'in conclusion', pattern: '\\bin\\s+conclusion\\b' },
];

const ACADEMIC_SLOP_CLICHES = [
  { label: 'multifaceted', pattern: '\\bmultifaceted\\b' },
  { label: 'intricate', pattern: '\\bintricat(?:e|ely)\\b|\\bintricacies\\b' },
  { label: 'meticulous', pattern: '\\bmeticulous(?:ly)?\\b' },
  { label: 'paramount', pattern: '\\bparamount\\b' },
  { label: 'burgeoning', pattern: '\\bburgeoning\\b' },
  { label: 'commendable', pattern: '\\bcommendable\\b' },
  { label: 'linchpin', pattern: '\\blinchpins?\\b' },
  { label: 'bolster', pattern: '\\bbolster(?:s|ed|ing)?\\b' },
  { label: 'garner', pattern: '\\bgarner(?:s|ed|ing)?\\b' },
  { label: 'ever-evolving', pattern: '\\bever[-\\s]evolving\\b' },
  { label: 'rapidly evolving', pattern: '\\brapidly[-\\s]evolving\\b' },
  { label: 'landscape of', pattern: '\\blandscape\\s+of\\b' },
  { label: 'shed light on', pattern: '\\bshed(?:s|ding)?\\s+light\\s+on\\b' },
  { label: 'pave the way', pattern: '\\bpav(?:e|es|ed|ing)\\s+the\\s+way\\b' },
  { label: 'plays a crucial/vital/pivotal/key role', pattern: '\\bplay(?:s|ed|ing)?\\s+a\\s+(?:crucial|vital|pivotal|key)\\s+role\\b' },
  { label: 'a deeper understanding', pattern: '\\ba\\s+(?:deeper|nuanced)\\s+understanding\\b' },
  { label: 'serves as a', pattern: '\\bserv(?:e|es|ed|ing)\\s+as\\s+a(?:n)?\\b' },
  { label: 'comprehensive overview', pattern: '\\bcomprehensive\\s+overview\\b' },
  { label: 'groundbreaking', pattern: '\\bgroundbreaking\\b' },
  { label: 'unprecedented', pattern: '\\bunprecedented\\b' },
  { label: 'it is noteworthy', pattern: '\\bit\\s+is\\s+noteworthy\\b' },
];

const PROTECTED_ROBUST_PATTERNS = [
  /\b(?:heteroskedasticity|cluster|outlier|distribution|statistically|numerically|fault|error|type)[-\s]+robust\b/gi,
  /\brobust\s+(?:standard\s+errors?|errors?|regression|estimat(?:e|es|ion|or|ors)|inference|checks?|tests?|variance|statistics?|optimization|control|error[-\s]+handling|fault[-\s]+handling|to|across|against|under)\b/gi,
  /\brobustness(?:\s+checks?|\s+tests?)?\b/gi,
];

const HEDGE_STACK_PATTERNS = [
  { label: 'could/may/might potentially/possibly/arguably', rx: /\b(?:could|may|might)\s+(?:potentially|possibly|arguably|conceivably)(?:\s+be)?\b/gi },
  { label: 'appears/seems to potentially/possibly/arguably', rx: /\b(?:appears|seems)\s+to\s+(?:potentially|possibly|arguably)\b/gi },
  { label: 'double hedge (suggest/indicate + may/might/could)', rx: /\b(?:potentially|possibly)\s+(?:suggests?|indicates?|implies?)\s+that\b[^.!?]{0,80}\b(?:may|might|could)\b/gi },
  { label: 'arguably may/might/could/potentially', rx: /\barguably\s+(?:may|might|could|potentially)\b/gi },
];

const WORDY_FILLER_PATTERNS = [
  { label: 'due to the fact that', rx: /\bdue\s+to\s+the\s+fact\s+that\b/gi },
  { label: 'in order to', rx: /\bin\s+order\s+to\b/gi },
  { label: 'utilize', rx: /\butiliz(?:e|es|ed|ing|ation)\b/gi },
  { label: 'conduct an investigation into', rx: /\bconduct(?:s|ed|ing)?\s+an?\s+investigation\s+into\b/gi },
  { label: 'a significant number of', rx: /\ba\s+significant\s+number\s+of\b/gi },
  { label: 'facilitate the', rx: /\bfacilitat(?:e|es|ed|ing)\s+the\b/gi },
  { label: 'in the event that', rx: /\bin\s+the\s+event\s+that\b/gi },
  { label: 'with regard to', rx: /\bwith\s+regards?\s+to\b/gi },
];

const REGISTER_PROFILES = {
  marketing: {
    emDashWordsPerAllowed: 120,
    emDashPenalty: 4,
    emDashCap: 16,
    minSentencesForBurstiness: 3,
    minBurstinessStd: 4.0,
    burstinessPenalty: 10,
    maxMeanSentenceLength: null,
    overlongPenalty: 0,
    passiveThresholdPct: 15,
    passivePenalty: 6,
    openerRx: /^(?:in today's|let's dive in|whether you're|it's important to note|at its core)/i,
    closerRx: /(?:in conclusion|ultimately, the choice is yours|here's to your success)/i,
    includeAcademicTells: false,
    protectRobustDomainTerms: false,
    includeMarketingExtraCliches: true,
    includeHedgeStacks: false,
    includeWordyFillers: false,
  },
  conversational: {
    emDashWordsPerAllowed: 120,
    emDashPenalty: 4,
    emDashCap: 16,
    minSentencesForBurstiness: 3,
    minBurstinessStd: 4.0,
    burstinessPenalty: 10,
    maxMeanSentenceLength: null,
    overlongPenalty: 0,
    passiveThresholdPct: 18,
    passivePenalty: 6,
    openerRx: /^(?:in today's|let's dive in|whether you're|it's important to note|at its core)/i,
    closerRx: /(?:in conclusion|ultimately, the choice is yours|here's to your success)/i,
    includeAcademicTells: false,
    protectRobustDomainTerms: false,
    includeMarketingExtraCliches: true,
    includeHedgeStacks: false,
    includeWordyFillers: false,
  },
  technical: {
    emDashWordsPerAllowed: 150,
    emDashPenalty: 3,
    emDashCap: 12,
    minSentencesForBurstiness: 3,
    minBurstinessStd: 3.0,
    burstinessPenalty: 8,
    maxMeanSentenceLength: 30,
    overlongPenalty: 6,
    passiveThresholdPct: 25,
    passivePenalty: 6,
    openerRx: /^(?:in today's|let's dive in|whether you're|it's important to note|at its core)/i,
    closerRx: /(?:ultimately, the choice is yours|here's to your success)/i,
    includeAcademicTells: true,
    protectRobustDomainTerms: true,
    includeMarketingExtraCliches: false,
    includeHedgeStacks: true,
    includeWordyFillers: true,
  },
  academic: {
    emDashWordsPerAllowed: 200,
    emDashPenalty: 3,
    emDashCap: 12,
    minSentencesForBurstiness: 4,
    minBurstinessStd: 2.2,
    burstinessPenalty: 6,
    maxMeanSentenceLength: 34,
    overlongPenalty: 6,
    passiveThresholdPct: 40,
    passivePenalty: 6,
    openerRx: /^(?:in today's|in the rapidly evolving|in an era of|let's dive in|whether you're|it's important to note|at its core)/i,
    closerRx: /(?:ultimately, the choice is yours|here's to your success|paves the way for future research|holds immense promise)/i,
    includeAcademicTells: true,
    protectRobustDomainTerms: true,
    includeMarketingExtraCliches: false,
    includeHedgeStacks: true,
    includeWordyFillers: true,
  },
};

const ABBREVIATIONS = [
  'et al.', 'e.g.', 'i.e.', 'cf.', 'vs.', 'etc.', 'ca.',
  'Figs.', 'Fig.', 'Eqs.', 'Eq.', 'Sec.', 'Tab.', 'Ch.',
  'No.', 'Vol.', 'pp.', 'p.', 'Dr.', 'Prof.', 'Mr.', 'Mrs.', 'Ms.', 'St.',
  'U.S.', 'U.K.', 'Ph.D.', 'M.D.',
];

const DOT_TOKEN = '__DOT__';

function parseArgs(argv) {
  const args = {};
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--input' && argv[i + 1]) args.input = argv[++i];
    else if (argv[i] === '--out-dir' && argv[i + 1]) args.outDir = argv[++i];
    else if (argv[i] === '--register' && argv[i + 1]) args.register = argv[++i];
  }
  return args;
}

export function splitSentencesSafe(text) {
  if (!text || !text.trim()) return [];
  let safe = text.trim();

  // Protect URLs
  safe = safe.replace(/(?:https?:\/\/|www\.)\S+/gi, (m) => m.replace(/\./g, DOT_TOKEN));

  // Protect decimal numbers (e.g., 0.014, 14.2%, 3.1)
  safe = safe.replace(/(\d)\.(\d)/g, '$1' + DOT_TOKEN + '$2');

  // Protect scholarly and common abbreviations
  for (const abbr of ABBREVIATIONS) {
    const escaped = abbr.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const rx = new RegExp('\\b' + escaped, 'gi');
    safe = safe.replace(rx, (m) => m.replace(/\./g, DOT_TOKEN));
  }

  return safe
    .split(/[.!?]+(?:\s+|$)/)
    .map((s) => s.replaceAll(DOT_TOKEN, '.').trim())
    .filter((s) => s.length > 0);
}

export function detectRegister(text) {
  const t = String(text || '');
  let academicScore = 0;
  let technicalScore = 0;
  let marketingScore = 0;

  // Academic signals
  if (/\([^)]*\b(?:19|20)\d{2}[a-z]?\b[^)]*\)|\b[A-Z][a-z]+\s+et\s+al\.?\s*\((?:19|20)\d{2}[a-z]?\)|\[\d+(?:\s*[-,]\s*\d+)*\]/.test(t)) {
    academicScore += 3;
  }
  if (/\b(?:et\s+al\.|e\.g\.|i\.e\.|cf\.|Fig(?:s)?\.|Eq(?:s)?\.|Table\s+\d+|Sec(?:tion)?\.?\s+\d+)/i.test(t)) {
    academicScore += 2;
  }
  if (/\b(?:p\s*[<>=]\s*0?\.\d+|n\s*=\s*\d+|\d+%\s*CI|ANOVA|regression|cohort|statistically\s+significant|null\s+hypothesis|p-value|standard\s+errors?|effect\s+size|longitudinal|meta-analysis|empirical|heteroskedasticity|bandwidth)\b/i.test(t)) {
    academicScore += 2;
  }
  const discourseMatches = t.match(/\b(?:this\s+study|the\s+present\s+study|our\s+findings|these\s+findings|prior\s+literature|existing\s+literature|previous\s+studies|prior\s+studies|methodology|participants\s+were|data\s+were|hypothesiz(?:e|ed|es)|hypothesise(?:d|s)?|theoretical\s+framework|literature\s+review|peer-reviewed|dissertation|manuscript|external\s+validity|policy\s+research|causal\s+effect)\b/gi) || [];
  const distinctDiscourse = new Set(discourseMatches.map((m) => m.toLowerCase())).size;
  if (distinctDiscourse >= 2) academicScore += 3;
  else if (distinctDiscourse === 1) academicScore += 2;

  // Technical signals
  if (/\x60\x60\x60|\x60[^\x60]+\x60|--[a-z][a-z0-9-]+/i.test(t)) {
    technicalScore += 2;
  }
  const techMatches = t.match(/\b(?:HTTP|REST|GraphQL|JSON|YAML|CLI|SDK|API|Dockerfile|Kubernetes|PostgreSQL|latency|throughput|endpoint|middleware|runtime|deployment|schema|stderr|stdout|microservice|webhook|mutex|refactor)\b/gi) || [];
  const distinctTech = new Set(techMatches.map((m) => m.toLowerCase())).size;
  if (distinctTech >= 2) technicalScore += 3;
  else if (distinctTech === 1) technicalScore += 2;

  // Marketing signals
  if (/\b(?:CTA|ROI|conversion|leads?|funnel|growth|brand|customers?|subscribe|book\s+a\s+demo|free\s+trial|sign\s+up|marketing|landing\s+page|cold\s+email|buyers?|clients?|game[-\s]changer|unlock\s+the\s+power|elevate\s+your|synergy)\b/i.test(t)) {
    marketingScore += 2;
  }

  if (academicScore >= 3) return 'academic';
  if (technicalScore >= 3) return 'technical';
  if (marketingScore >= 2) return 'marketing';
  return 'conversational';
}

function collectPatternHits(text, list) {
  const hits = [];
  for (const item of list) {
    const rx = new RegExp(item.pattern, 'gi');
    const matches = text.match(rx);
    if (matches && matches.length > 0) {
      hits.push({ phrase: item.label, count: matches.length });
    }
  }
  return hits;
}

function collectRegexHits(text, list) {
  const hits = [];
  for (const item of list) {
    const rx = new RegExp(item.rx.source, item.rx.flags);
    const matches = text.match(rx);
    if (matches && matches.length > 0) {
      hits.push({ phrase: item.label, count: matches.length });
    }
  }
  return hits;
}

function evaluateRobustTerm(text, protectDomainTerms) {
  const allMatches = [...text.matchAll(/\brobust\b/gi)];
  const protectedTerms = [];
  if (!protectDomainTerms) {
    if (allMatches.length > 0) {
      return {
        flaggedCount: allMatches.length,
        protectedTerms,
      };
    }
    return { flaggedCount: 0, protectedTerms };
  }

  const protectedSpans = [];
  const seen = new Set();
  for (const rx of PROTECTED_ROBUST_PATTERNS) {
    const clone = new RegExp(rx.source, rx.flags);
    for (const m of text.matchAll(clone)) {
      const start = m.index ?? 0;
      const end = start + m[0].length;
      protectedSpans.push([start, end]);
      const normalized = m[0].trim().toLowerCase();
      if (!seen.has(normalized)) {
        seen.add(normalized);
        protectedTerms.push(m[0].trim());
      }
    }
  }

  let unprotected = 0;
  for (const m of allMatches) {
    const pos = m.index ?? 0;
    const isCovered = protectedSpans.some(([s, e]) => pos >= s && pos < e);
    if (!isCovered) unprotected++;
  }

  return { flaggedCount: unprotected, protectedTerms };
}

export function lintHumanVoice(input, options = {}) {
  const text = typeof input === 'string' ? input : String(input.text ?? '');
  const rawReq = String(
    options.register ?? (typeof input === 'object' && input ? input.register : undefined) ?? 'auto',
  ).toLowerCase();

  let register;
  let registerSource;
  if (VALID_REGISTERS.has(rawReq)) {
    register = rawReq;
    registerSource = 'explicit';
  } else {
    register = detectRegister(text);
    registerSource = 'auto-detected';
  }

  const profile = REGISTER_PROFILES[register];
  const words = text.trim().split(/\s+/).filter(Boolean);
  const wordCount = words.length;

  // Phrases & domain-term protection
  const flaggedPhrases = collectPatternHits(text, UNIVERSAL_CLICHES);
  if (profile.includeMarketingExtraCliches) {
    flaggedPhrases.push(...collectPatternHits(text, MARKETING_EXTRA_CLICHES));
  }
  if (profile.includeAcademicTells) {
    flaggedPhrases.push(...collectPatternHits(text, ACADEMIC_SLOP_CLICHES));
  }

  const robustEval = evaluateRobustTerm(text, profile.protectRobustDomainTerms);
  if (robustEval.flaggedCount > 0) {
    flaggedPhrases.push({ phrase: 'robust', count: robustEval.flaggedCount });
  }
  const protectedTerms = robustEval.protectedTerms;

  const totalCliches = flaggedPhrases.reduce((s, p) => s + p.count, 0);

  // Hedge stacks & wordy fillers (academic & technical registers)
  const hedgeStacks = profile.includeHedgeStacks ? collectRegexHits(text, HEDGE_STACK_PATTERNS) : [];
  const totalHedgeStacks = hedgeStacks.reduce((s, p) => s + p.count, 0);

  const wordyFillers = profile.includeWordyFillers ? collectRegexHits(text, WORDY_FILLER_PATTERNS) : [];
  const totalWordyFillers = wordyFillers.reduce((s, p) => s + p.count, 0);

  // Em-dashes
  const emDashCount = (text.match(/—|--/g) || []).length;
  const allowedEmDashes = Math.max(1, Math.floor(wordCount / profile.emDashWordsPerAllowed));
  const excessEmDashes = Math.max(0, emDashCount - allowedEmDashes);

  // Abbreviation-safe sentence segmentation & cadence metrics
  const sentences = splitSentencesSafe(text);
  const lengths = sentences.map((s) => s.split(/\s+/).filter(Boolean).length);
  const meanLenRaw = lengths.length ? lengths.reduce((a, b) => a + b, 0) / lengths.length : 0;
  const meanSentenceLength = Math.round(meanLenRaw * 100) / 100;
  const variance = lengths.length > 1
    ? lengths.reduce((sum, len) => sum + (len - meanLenRaw) ** 2, 0) / lengths.length
    : 0;
  const burstinessStd = Math.round(Math.sqrt(variance) * 100) / 100;

  // Per-sentence passive voice calculation (strictly 0-100%)
  const passiveSentenceRx = /\b(?:is|are|was|were|be|been|being)\s+(?:[a-z]+ed|shown|found|seen|done|made|given|taken|built|drawn|known|chosen|written|driven|held|kept|led|set|run)\b/i;
  const passiveSentenceCount = sentences.filter((s) => passiveSentenceRx.test(s)).length;
  const passivePct = sentences.length ? Math.round((passiveSentenceCount / sentences.length) * 100) : 0;

  // Openers / closers
  const hasRoboticOpener = profile.openerRx.test(text.trim());
  const hasRoboticCloser = profile.closerRx.test(text.trim());

  // Score deductions
  const deductions = {
    cliches: Math.min(48, totalCliches * 6),
    emDashes: Math.min(profile.emDashCap, excessEmDashes * profile.emDashPenalty),
    flatCadence:
      sentences.length >= profile.minSentencesForBurstiness && burstinessStd < profile.minBurstinessStd
        ? profile.burstinessPenalty
        : 0,
    overlongSentences:
      profile.maxMeanSentenceLength !== null && meanSentenceLength > profile.maxMeanSentenceLength
        ? profile.overlongPenalty
        : 0,
    openerOrCloser: hasRoboticOpener || hasRoboticCloser ? 8 : 0,
    passiveVoice: passivePct > profile.passiveThresholdPct ? profile.passivePenalty : 0,
    hedgeStacks: Math.min(12, totalHedgeStacks * 4),
    wordyFillers: Math.min(12, totalWordyFillers * 3),
  };

  const totalDeduction = Object.values(deductions).reduce((a, b) => a + b, 0);
  const score = Math.max(0, 100 - totalDeduction);
  const verdict = score >= 85 ? 'PASS_HUMAN' : score >= 60 ? 'LIGHT_POLISH' : 'HEAVY_AI_SLOP';

  return {
    verdict,
    humanVoiceScore: score,
    register,
    registerSource,
    wordCount,
    sentenceCount: sentences.length,
    meanSentenceLength,
    burstinessStd,
    emDashCount,
    excessEmDashes,
    passivePct,
    passiveThresholdPct: profile.passiveThresholdPct,
    hasRoboticOpener,
    hasRoboticCloser,
    totalClicheHits: totalCliches,
    flaggedPhrases,
    hedgeStacks,
    wordyFillers,
    protectedTerms,
    deductions,
  };
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  if (!args.input) {
    console.error('Usage: node scripts/ai-slop-humanizer-linter.js --input <draft.json|txt|md> [--register auto|marketing|conversational|academic|technical] [--out-dir ./humanizer-output]');
    process.exit(1);
  }
  const absInput = path.resolve(args.input);
  const rawText = fs.readFileSync(absInput, 'utf8');
  const payload = absInput.toLowerCase().endsWith('.json') ? JSON.parse(rawText) : rawText;
  const result = lintHumanVoice(payload, args.register ? { register: args.register } : {});
  if (args.outDir) {
    const dir = path.resolve(args.outDir);
    fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, 'human-voice-report.json'), JSON.stringify(result, null, 2) + '\n', 'utf8');
  }
  console.log(JSON.stringify(result, null, 2));
}

const isDirect = process.argv[1] && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url));
if (isDirect) main();
