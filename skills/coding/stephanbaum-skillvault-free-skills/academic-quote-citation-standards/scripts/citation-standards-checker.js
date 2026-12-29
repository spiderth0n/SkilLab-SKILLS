#!/usr/bin/env node
/**
 * citation-standards-checker.js — Multi-style quote & citation standards auditor.
 * Supports: apa7 | mla9 | chicago17 | ieee | harvard. Offline ($0.00), Node >= 20.
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const BLOCK_QUOTE_THRESHOLDS = {
  apa7: 40,
  mla9: 45,
  chicago17: 100,
  ieee: 40,
  harvard: 40,
};

function stripDiacritics(str) {
  return String(str || '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/ø/g, 'o')
    .replace(/Ø/g, 'O')
    .replace(/ß/g, 'ss')
    .toLowerCase()
    .trim();
}

function getSurnameFromString(raw) {
  const clean = String(raw || '').trim();
  if (!clean) return '';
  if (clean.includes(',')) {
    return stripDiacritics(clean.split(',')[0].replace(/[^\p{L}'’\-\s]/gu, ''));
  }
  const parts = clean.replace(/[^\p{L}'’\-\s]/gu, '').trim().split(/\s+/);
  return stripDiacritics(parts[parts.length - 1] || '');
}

function normalizeRefEntry(entry, idx) {
  if (typeof entry === 'string') {
    const yearMatch = entry.match(/\((\d{4}[a-z]?)\)|\b((?:19|20)\d{2}[a-z]?)\b/);
    const year = yearMatch ? yearMatch[1] || yearMatch[2] : '';
    const leadPart = entry.split(/\(|\.|,\s*\d{4}/)[0] || '';
    const firstSurname = getSurnameFromString(leadPart.split(/,|&|\band\b/i)[0] || '');
    const doiMatch = entry.match(/(?:https?:\/\/(?:dx\.)?doi\.org\/|doi:\s*)(10\.\d{4,9}\/[^\s;,]+)/i);
    return {
      index: idx + 1,
      id: `ref${idx + 1}`,
      raw: entry,
      authors: leadPart ? [leadPart.trim()] : [],
      firstSurname,
      year: String(year),
      title: entry.slice(0, 120),
      doiRaw: doiMatch ? doiMatch[0] : '',
      doi: doiMatch ? doiMatch[1].replace(/[.)]+$/, '') : '',
    };
  }

  const authors = Array.isArray(entry?.authors) ? entry.authors : entry?.author ? [entry.author] : [];
  const firstSurname = authors.length ? getSurnameFromString(authors[0]) : '';
  const doiRaw = String(entry?.doi || '');
  const doiCleanMatch = doiRaw.match(/(10\.\d{4,9}\/[^\s;,]+)/i);
  return {
    index: idx + 1,
    id: entry?.id || `${firstSurname || 'ref'}${String(entry?.year || idx + 1)}`,
    raw: '',
    authors,
    firstSurname,
    year: String(entry?.year || ''),
    title: String(entry?.title || ''),
    journal: String(entry?.journal || ''),
    volume: String(entry?.volume || ''),
    issue: String(entry?.issue || ''),
    pages: String(entry?.pages || ''),
    publisher: String(entry?.publisher || ''),
    url: String(entry?.url || ''),
    type: String(entry?.type || (entry?.journal ? 'article' : 'book')),
    doiRaw,
    doi: doiCleanMatch ? doiCleanMatch[1].replace(/[.)]+$/, '') : '',
  };
}

function formatAuthorShort(raw) {
  const clean = String(raw || '').trim();
  if (clean.includes(',')) return clean;
  const parts = clean.split(/\s+/);
  if (parts.length === 1) return parts[0];
  const last = parts.pop();
  const initials = parts.map((p) => `${p[0].toUpperCase()}.`).join(' ');
  return `${last}, ${initials}`;
}

function formatReference(ref, style) {
  if (ref.raw) return ref.raw;
  const authors = ref.authors.map(formatAuthorShort);
  const doiStr = ref.doi ? `https://doi.org/${ref.doi}` : ref.url || '';
  if (style === 'apa7' || style === 'harvard') {
    const authText =
      authors.length === 0
        ? '[MISSING: Author]'
        : authors.length === 1
          ? authors[0]
          : authors.length === 2
            ? `${authors[0]}, & ${authors[1]}`
            : `${authors.slice(0, -1).join(', ')}, & ${authors[authors.length - 1]}`;
    const volIssue = ref.volume ? (ref.issue ? `, *${ref.volume}*(${ref.issue})` : `, *${ref.volume}*`) : '';
    const pages = ref.pages ? `, ${ref.pages}` : '';
    const container = ref.journal ? ` *${ref.journal}*${volIssue}${pages}.` : ref.publisher ? ` ${ref.publisher}.` : '';
    const yearStr = style === 'apa7' ? `(${ref.year || 'n.d.'}).` : `(${ref.year || 'n.d.'})`;
    return `${authText} ${yearStr} ${ref.title}.${container}${doiStr ? ` ${doiStr}` : ''}`.replace(/\s+/g, ' ').trim();
  }
  if (style === 'mla9') {
    const first = ref.authors[0] || '[MISSING: Author]';
    const more = ref.authors.length > 2 ? ', et al.' : ref.authors.length === 2 ? `, and ${ref.authors[1]}` : '';
    const container = ref.journal ? ` *${ref.journal}*,` : '';
    const volIssue = ref.volume ? ` vol. ${ref.volume},` : '';
    const issue = ref.issue ? ` no. ${ref.issue},` : '';
    const pages = ref.pages ? ` pp. ${ref.pages}.` : '.';
    return `${first}${more}. "${ref.title}."${container}${volIssue}${issue} ${ref.year || 'n.d.'},${pages}${doiStr ? ` ${doiStr}.` : ''}`.replace(/\s+/g, ' ').trim();
  }
  if (style === 'chicago17') {
    const authText = ref.authors.join(', ') || '[MISSING: Author]';
    const container = ref.journal ? ` *${ref.journal}* ${ref.volume || ''}${ref.issue ? `, no. ${ref.issue}` : ''} (${ref.year || 'n.d.'})${ref.pages ? `: ${ref.pages}` : ''}.` : ` ${ref.publisher || ''} ${ref.year || 'n.d.'}.`;
    return `${authText}. "${ref.title}."${container}${doiStr ? ` ${doiStr}.` : ''}`.replace(/\s+/g, ' ').trim();
  }
  // IEEE
  const authInit = ref.authors.join(', ') || '[MISSING: Author]';
  const venue = ref.journal ? `, *${ref.journal}*` : '';
  const vol = ref.volume ? `, vol. ${ref.volume}` : '';
  const no = ref.issue ? `, no. ${ref.issue}` : '';
  const pp = ref.pages ? `, pp. ${ref.pages}` : '';
  const doiPart = ref.doi ? `, doi: ${ref.doi}` : '';
  return `[${ref.index}] ${authInit}, "${ref.title}"${venue}${vol}${no}${pp}, ${ref.year || 'n.d.'}${doiPart}.`.replace(/\s+/g, ' ').trim();
}

function escapeBib(str) {
  return String(str || '').replace(/([&%$#_])/g, '\\$1').replace(/[{}]/g, '');
}

function formatBibtex(ref, usedKeys = new Set()) {
  const baseKey = `${(ref.firstSurname || 'source').replace(/[^a-z0-9]/g, '')}${String(ref.year || ref.index).replace(/[^0-9a-z]/gi, '')}`;
  let key = baseKey;
  let suffix = 2;
  while (usedKeys.has(key)) {
    key = `${baseKey}_${suffix++}`;
  }
  usedKeys.add(key);
  const entryType = ref.type === 'book' || (!ref.journal && ref.publisher) ? 'book' : 'article';
  const lines = [`@${entryType}{${key},`];
  lines.push(`  author = {${escapeBib(ref.authors.join(' and '))}},`);
  lines.push(`  title = {{${escapeBib(ref.title)}}},`);
  if (ref.journal) lines.push(`  journal = {${escapeBib(ref.journal)}},`);
  if (ref.publisher && !ref.journal) lines.push(`  publisher = {${escapeBib(ref.publisher)}},`);
  if (ref.volume) lines.push(`  volume = {${escapeBib(ref.volume)}},`);
  if (ref.issue) lines.push(`  number = {${escapeBib(ref.issue)}},`);
  if (ref.pages) lines.push(`  pages = {${escapeBib(ref.pages.replace(/–/g, '--'))}},`);
  if (ref.year) lines.push(`  year = {${escapeBib(ref.year)}},`);
  if (ref.doi) lines.push(`  doi = {${ref.doi}},`);
  if (ref.url && !ref.doi) lines.push(`  url = {${ref.url}},`);
  lines.push('}');
  return lines.join('\n');
}

function checkQuotes(text, style, issues) {
  const blockLimit = BLOCK_QUOTE_THRESHOLDS[style] || 40;
  const quoteRx = /["“]([^"”]{1,2000})["”]/g;
  const quotes = [];
  let match;
  while ((match = quoteRx.exec(text)) !== null) {
    const content = match[1].trim();
    const words = content.split(/\s+/).filter(Boolean);
    const wordCount = words.length;
    const endIdx = match.index + match[0].length;
    const startIdx = match.index;
    const trailingWindow = text.slice(endIdx, Math.min(text.length, endIdx + 90));
    const leadingWindow = text.slice(Math.max(0, startIdx - 110), startIdx);

    // Detect if block-quoted (preceded by newline + > or 4+ spaces)
    const isBlockFormatted = /(?:^|\n)(?:>|\s{4,})[^\n]*$/.test(leadingWindow);

    // Detect pinpoint locator near the quote
    const hasExplicitLocator =
      /(?:pp?\.|para\.|paras\.|sec\.|ch\.|§)\s*\d+/i.test(trailingWindow) ||
      /(?:pp?\.|para\.|sec\.|ch\.|§)\s*\d+/i.test(leadingWindow);
    const hasMlaLocator = /\([\p{L}'’\-\s]+\s+\d+(?:[-–]\d+)?\)/u.test(trailingWindow) || /\(\d+(?:[-–]\d+)?\)/.test(trailingWindow);
    const hasChicagoLocator = /\([\p{L}'’\-\s]+\d{4}[a-z]?,\s*\d+(?:[-–]\d+)?\)/u.test(trailingWindow);
    const hasLocator =
      hasExplicitLocator ||
      (style === 'mla9' && hasMlaLocator) ||
      (style === 'chicago17' && hasChicagoLocator);

    quotes.push({ wordCount, isBlockFormatted, hasLocator, preview: content.slice(0, 60) });

    if (wordCount >= blockLimit && !isBlockFormatted) {
      issues.push({
        code: 'BLOCK_QUOTE_REQUIRED',
        severity: 'MAJOR',
        excerpt: `"${content.slice(0, 55)}..." (${wordCount} words)`,
        fix: `Format as an indented block quote without quotation marks (${style.toUpperCase()} threshold: >= ${blockLimit} words).`,
      });
    }

    if (wordCount >= 5 && !hasLocator) {
      issues.push({
        code: 'MISSING_DIRECT_QUOTE_LOCATOR',
        severity: 'INTEGRITY',
        excerpt: `"${content.slice(0, 55)}..." (${wordCount} words)`,
        fix:
          style === 'mla9'
            ? 'Add MLA page locator immediately after closing quote, e.g. (Author 45).'
            : style === 'chicago17'
              ? 'Add Chicago page locator, e.g. (Author 2024, 45).'
              : style === 'ieee'
                ? 'Add IEEE pinpoint locator inside bracket, e.g. [1, p. 45].'
                : `Add pinpoint locator (p., pp., para., or sec.) for this direct quote, e.g. (Author, 2024, p. 45).`,
      });
    }
  }
  return quotes;
}

function checkStyleTraps(text, refs, style, issues) {
  // Missing period after "et al"
  for (const m of text.matchAll(/\bet\s+al(?!\.)\b/gi)) {
    issues.push({
      code: 'ET_AL_PERIOD_MISSING',
      severity: 'MINOR',
      excerpt: m[0],
      fix: 'Change "et al" to "et al." (period required after abbreviation "al.").',
    });
  }

  // Deprecated DOI formats in text or raw references
  const combinedForDoi = [text, ...refs.map((r) => r.doiRaw)].filter(Boolean).join('\n');
  for (const m of combinedForDoi.matchAll(/http:\/\/dx\.doi\.org\/10\.\d{4,9}\/[^\s;,)]+|\bdoi:\s*10\.\d{4,9}\/[^\s;,)]+/gi)) {
    if (style === 'apa7' || style === 'mla9' || style === 'chicago17' || style === 'harvard') {
      issues.push({
        code: 'DEPRECATED_DOI_FORMAT',
        severity: 'MINOR',
        excerpt: m[0],
        fix: `Use canonical HTTPS resolver: https://doi.org/${m[0].replace(/^.*?10\./, '10.')}`,
      });
    }
  }

  // Malformed DOIs
  for (const r of refs) {
    if (r.doiRaw && !/^((?:https?:\/\/(?:dx\.)?doi\.org\/|doi:\s*)?10\.\d{4,9}\/\S+)$/i.test(r.doiRaw.trim())) {
      issues.push({
        code: 'MALFORMED_DOI',
        severity: 'MINOR',
        excerpt: r.doiRaw,
        fix: 'Fix malformed DOI prefix or remove whitespace (expected 10.XXXX/...).',
      });
    }
  }

  if (style === 'apa7') {
    // 3+ authors written out in parenthetical or narrative citation
    const threeAuthorParenRx = /\(([\p{L}][\p{L}'’\-]+,\s+[\p{L}][\p{L}'’\-]+,\s+(?:&|and)\s+[\p{L}][\p{L}'’\-]+,\s*\d{4}[a-z]?)/gu;
    for (const m of text.matchAll(threeAuthorParenRx)) {
      const firstAuthor = m[1].split(',')[0].trim();
      const year = m[1].match(/\d{4}[a-z]?/)?.[0] || '';
      issues.push({
        code: 'APA7_ET_AL_REQUIRED',
        severity: 'MAJOR',
        excerpt: `(${m[1]})`,
        fix: `In APA 7, use "et al." from the FIRST citation for 3+ authors: (${firstAuthor} et al., ${year}).`,
      });
    }
    // "and" inside parenthetical citation: (Smith and Jones, 2024)
    const andInParenRx = /\(([\p{L}][\p{L}'’\-]+)\s+and\s+([\p{L}][\p{L}'’\-]+),\s*(\d{4}[a-z]?[^)]*)\)/gu;
    for (const m of text.matchAll(andInParenRx)) {
      issues.push({
        code: 'APA7_AMPERSAND_IN_PARENTHETICAL',
        severity: 'MINOR',
        excerpt: m[0],
        fix: `Use "&" inside parenthetical citations: (${m[1]} & ${m[2]}, ${m[3]}).`,
      });
    }
    // "&" in narrative citation: Smith & Jones (2024)
    const ampInNarrRx = /([\p{L}][\p{L}'’\-]+)\s+&\s+([\p{L}][\p{L}'’\-]+)\s*\((\d{4}[a-z]?)\)/gu;
    for (const m of text.matchAll(ampInNarrRx)) {
      issues.push({
        code: 'APA7_AND_IN_NARRATIVE',
        severity: 'MINOR',
        excerpt: m[0],
        fix: `Spell out "and" in narrative citations: ${m[1]} and ${m[2]} (${m[3]}).`,
      });
    }
  }

  if (style === 'mla9') {
    // Comma between author and page: (Smith, 45)
    for (const m of text.matchAll(/\(([\p{L}][\p{L}'’\-]+),\s+(\d+(?:[-–]\d+)?)\)/gu)) {
      issues.push({
        code: 'MLA9_NO_COMMA_BEFORE_PAGE',
        severity: 'MINOR',
        excerpt: m[0],
        fix: `Remove comma between author and page in MLA 9: (${m[1]} ${m[2]}).`,
      });
    }
  }

  if (style === 'ieee') {
    const bracketRx = /\[(\d+(?:\s*[-–,]\s*\d+)*)(?:,\s*pp?\.\s*\d+(?:[-–]\d+)?)?\]/g;
    const seen = [];
    for (const m of text.matchAll(bracketRx)) {
      const nums = m[1].split(/[,]/).flatMap((part) => {
        const range = part.trim().match(/^(\d+)\s*[-–]\s*(\d+)$/);
        if (range) {
          const out = [];
          for (let n = Number(range[1]); n <= Number(range[2]); n++) out.push(n);
          return out;
        }
        return [Number(part.trim())];
      });
      for (const n of nums) {
        if (refs.length > 0 && (n < 1 || n > refs.length)) {
          issues.push({
            code: 'IEEE_INDEX_OUT_OF_RANGE',
            severity: 'INTEGRITY',
            excerpt: `[${n}]`,
            fix: `Reference [${n}] exceeds bibliography length (${refs.length}). Add missing entry or correct index.`,
          });
        }
        if (!seen.includes(n)) seen.push(n);
      }
    }
    for (let i = 1; i < seen.length; i++) {
      if (seen[i] > seen[i - 1] + 1) {
        issues.push({
          code: 'IEEE_NON_SEQUENTIAL_ORDER',
          severity: 'MINOR',
          excerpt: `[${seen[i - 1]}] → [${seen[i]}]`,
          fix: 'Number IEEE citations sequentially in order of first appearance.',
        });
        break;
      }
    }
  }
}

function extractInTextCitations(text, style) {
  const cites = [];
  if (style === 'ieee') {
    for (const m of text.matchAll(/\[(\d+(?:\s*[-–,]\s*\d+)*)(?:,\s*pp?\.\s*\d+(?:[-–]\d+)?)?\]/g)) {
      for (const part of m[1].split(',')) {
        const range = part.trim().match(/^(\d+)\s*[-–]\s*(\d+)$/);
        if (range) {
          for (let n = Number(range[1]); n <= Number(range[2]); n++) {
            cites.push({ raw: `[${n}]`, index: n });
          }
        } else {
          cites.push({ raw: `[${part.trim()}]`, index: Number(part.trim()) });
        }
      }
    }
    return cites;
  }

  if (style === 'mla9') {
    for (const m of text.matchAll(/\(([\p{L}][\p{L}'’\-]+)(?:\s+et\s+al\.|\s+and\s+[\p{L}][\p{L}'’\-]+)?,?\s+\d+(?:[-–]\d+)?\)/gu)) {
      cites.push({ raw: m[0], surname: stripDiacritics(m[1]), year: '' });
    }
    return cites;
  }

  // Author-year (APA 7, Chicago 17, Harvard) — guard against non-citation parentheticals
  const NON_AUTHOR_WORDS = new Set(['total', 'mean', 'median', 'since', 'between', 'range', 'fiscal', 'year', 'years', 'cohort', 'table', 'fig', 'figure', 'appendix', 'wave', 'study', 'sample', 'period', 'from', 'after', 'before', 'around', 'circa']);
  const blockRx = /\(([^()]*\d{4}[a-z]?[^()]*)\)/g;
  for (const bm of text.matchAll(blockRx)) {
    for (const seg of bm[1].split(';')) {
      const sm = seg.trim().match(/^([\p{L}][\p{L}'’\-]+)(?:[^\d]{0,60}?)(?:,\s*|\s+)(\d{4}[a-z]?)/u);
      if (sm && !NON_AUTHOR_WORDS.has(stripDiacritics(sm[1]))) {
        cites.push({ raw: seg.trim(), surname: stripDiacritics(sm[1]), year: sm[2] });
      }
    }
  }
  const narrRx = /([\p{L}][\p{L}'’\-]+)(?:\s+et\s+al\.|\s+(?:and|&)\s+[\p{L}][\p{L}'’\-]+)?\s*\((\d{4}[a-z]?)(?:,\s*(?:pp?\.|para\.|sec\.|ch\.|§)\s*\d+(?:[-–]\d+)?)?\)/gu;
  for (const nm of text.matchAll(narrRx)) {
    if (!NON_AUTHOR_WORDS.has(stripDiacritics(nm[1]))) {
      cites.push({ raw: nm[0], surname: stripDiacritics(nm[1]), year: nm[2] });
    }
  }
  return cites;
}

export function auditCitationStandards(input) {
  const style = String(input?.style || 'apa7').toLowerCase();
  if (!Object.prototype.hasOwnProperty.call(BLOCK_QUOTE_THRESHOLDS, style)) {
    throw new Error(`Unsupported style "${style}". Use apa7, mla9, chicago17, ieee, or harvard.`);
  }
  const text = String(input?.text || '').trim();
  if (!text) throw new Error('Input JSON must include a non-empty "text" field.');

  const refs = (Array.isArray(input?.references) ? input.references : []).map(normalizeRefEntry);
  const issues = [];
  const quotes = checkQuotes(text, style, issues);
  checkStyleTraps(text, refs, style, issues);

  // Bi-directional cross-match
  const inText = extractInTextCitations(text, style);
  const orphanCitations = [];
  const yearMismatches = [];
  const matchedRefIds = new Set();

  if (refs.length > 0) {
    if (style === 'ieee') {
      for (const c of inText) {
        const ref = refs.find((r) => r.index === c.index);
        if (ref) matchedRefIds.add(ref.id);
        else orphanCitations.push(c.raw);
      }
    } else {
      for (const c of inText) {
        const sameAuthor = refs.filter((r) => r.firstSurname === c.surname);
        if (sameAuthor.length === 0) {
          if (!orphanCitations.includes(c.raw)) {
            orphanCitations.push(c.raw);
            issues.push({
              code: 'ORPHAN_CITATION',
              severity: 'INTEGRITY',
              excerpt: c.raw,
              fix: `Cited in text but missing from reference list. Add full bibliographic entry for ${c.raw}.`,
            });
          }
        } else if (style === 'mla9' || sameAuthor.some((r) => r.year === c.year)) {
          const hit = sameAuthor.find((r) => style === 'mla9' || r.year === c.year);
          matchedRefIds.add(hit.id);
        } else {
          const mismatchMsg = `${c.raw} (reference has ${sameAuthor.map((r) => r.year || 'n.d.').join('/')})`;
          if (!yearMismatches.includes(mismatchMsg)) {
            yearMismatches.push(mismatchMsg);
            matchedRefIds.add(sameAuthor[0].id);
            issues.push({
              code: 'YEAR_MISMATCH',
              severity: 'INTEGRITY',
              excerpt: mismatchMsg,
              fix: 'Verify exact publication year and align in-text citation with reference list.',
            });
          }
        }
      }
    }
  }

  const uncitedReferences = refs
    .filter((r) => !matchedRefIds.has(r.id))
    .map((r) => `${r.firstSurname || r.id} (${r.year || 'n.d.'})`);
  for (const u of uncitedReferences) {
    issues.push({
      code: 'UNCITED_REFERENCE',
      severity: 'MINOR',
      excerpt: u,
      fix: 'Reference appears in bibliography but is never cited in text. Cite or remove.',
    });
  }

  // Score calculation
  let penalty = 0;
  for (const iss of issues) {
    if (iss.severity === 'INTEGRITY') penalty += 18;
    else if (iss.severity === 'MAJOR') penalty += 12;
    else penalty += 6;
  }
  const complianceScore = Math.max(0, 100 - Math.min(100, penalty));
  const hasIntegrityBlock =
    orphanCitations.length > 0 ||
    yearMismatches.length > 0 ||
    issues.some((i) => i.code === 'MISSING_DIRECT_QUOTE_LOCATOR' || i.code === 'IEEE_INDEX_OUT_OF_RANGE');

  let verdict = 'SUBMISSION_CLEAN';
  if (hasIntegrityBlock || complianceScore < 65) verdict = 'INTEGRITY_BLOCK_ORPHANS';
  else if (complianceScore < 90 || issues.length > 0) verdict = 'FORMAT_FIXES_REQUIRED';

  const formattedReferences = refs.map((r) => formatReference(r, style));
  const usedBibKeys = new Set();
  const bibtex = refs.map((r) => formatBibtex(r, usedBibKeys)).join('\n\n');

  return {
    style,
    blockQuoteThresholdWords: BLOCK_QUOTE_THRESHOLDS[style],
    complianceScore,
    verdict,
    quotesChecked: quotes.length,
    inTextCitationsFound: inText.length,
    referencesProvided: refs.length,
    orphanCitations,
    yearMismatches,
    uncitedReferences,
    issueCount: issues.length,
    topFixes: issues.slice(0, 3),
    issues,
    formattedReferences,
    bibtex,
  };
}

function csvCell(v) {
  return `"${String(v ?? '').replace(/"/g, '""')}"`;
}

function writeArtifacts(outDir, report) {
  fs.mkdirSync(outDir, { recursive: true });
  const md = [
    '# Academic Quote & Citation Standards Audit',
    '',
    `**STYLE:** ${report.style.toUpperCase()} | **VERDICT:** \`${report.verdict}\` (${report.complianceScore}/100)`,
    `**Summary:** ${report.quotesChecked} quote(s) · ${report.inTextCitationsFound} citation(s) · ${report.orphanCitations.length} orphan(s) · ${report.yearMismatches.length} year mismatch(es) · ${report.uncitedReferences.length} uncited ref(s)`,
    '',
    '## Issues Found',
    ...(report.issues.length
      ? report.issues.map((i, idx) => `${idx + 1}. **[${i.severity}] ${i.code}** — \`${i.excerpt}\` → ${i.fix}`)
      : ['- Zero formatting or integrity issues found.']),
    '',
  ].join('\n');

  const csvRows = [
    'code,severity,excerpt,fix',
    ...report.issues.map((i) => [csvCell(i.code), csvCell(i.severity), csvCell(i.excerpt), csvCell(i.fix)].join(',')),
  ];

  const refsMd = [`# Formatted References (${report.style.toUpperCase()})`, '', ...report.formattedReferences.map((r) => `- ${r}`), ''].join('\n');

  fs.writeFileSync(path.join(outDir, 'citation-audit.md'), md, 'utf8');
  fs.writeFileSync(path.join(outDir, 'citation-issues.csv'), csvRows.join('\n'), 'utf8');
  fs.writeFileSync(path.join(outDir, 'formatted-references.md'), refsMd, 'utf8');
  fs.writeFileSync(path.join(outDir, 'references.bib'), report.bibtex + '\n', 'utf8');
  fs.writeFileSync(path.join(outDir, 'citation-audit.json'), JSON.stringify(report, null, 2), 'utf8');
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
      } else args[k] = true;
    }
  }
  return args;
}

const isDirectRun =
  process.argv[1] && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url));

if (isDirectRun) {
  const args = parseCliArgs(process.argv.slice(2));
  if (args.help || !args.input) {
    console.log('Usage: node scripts/citation-standards-checker.js --input <file.json> [--style apa7|mla9|chicago17|ieee|harvard] [--out-dir <dir>]');
    process.exit(args.help ? 0 : 1);
  }
  const raw = JSON.parse(fs.readFileSync(path.resolve(args.input), 'utf8'));
  if (args.style) raw.style = args.style;
  const report = auditCitationStandards(raw);
  if (args['out-dir']) writeArtifacts(path.resolve(args['out-dir']), report);
  console.log(JSON.stringify(report, null, 2));
}
