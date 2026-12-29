#!/usr/bin/env node
'use strict';

const fs = require('node:fs');
const path = require('node:path');

const BT = String.fromCharCode(96);

function parseArgs(argv) {
  const args = { input: null, outDir: './fact-check-output', refYear: 2026 };
  for (let i = 2; i < argv.length; i += 1) {
    const a = argv[i];
    if (a === '--input' && argv[i + 1]) {
      args.input = argv[++i];
    } else if (a === '--out-dir' && argv[i + 1]) {
      args.outDir = argv[++i];
    } else if (a === '--ref-year' && argv[i + 1]) {
      args.refYear = Number(argv[++i]) || 2026;
    } else if (a === '--help' || a === '-h') {
      console.log('Usage: node scripts/report-fact-audit-engine.js --input <claims.json> [--out-dir ./fact-check-output] [--ref-year 2026]');
      process.exit(0);
    }
  }
  return args;
}

function csvCell(val) {
  const s = String(val === undefined || val === null ? '' : val);
  if (/[",\n\r]/.test(s)) return '"' + s.replace(/"/g, '""') + '"';
  return s;
}

function normalizeUnit(u) {
  if (!u) return '';
  return String(u).trim().toLowerCase().replace(/\s+/g, '');
}

function isPlaceholderUrl(url) {
  if (!url) return false;
  const lower = String(url).toLowerCase();
  return (
    /(^|\/|\.)example\.(com|org|net)\b/.test(lower) ||
    /\btbd\b|placeholder|your-domain|localhost|127\.0\.0\.1/.test(lower)
  );
}

function normalizeTextForMatch(text) {
  return String(text || '')
    .toLowerCase()
    .replace(/[^a-z0-9\s%$.]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function classifyClaim(claim) {
  const text = String(claim.text || '');
  const tags = [];
  if (claim.claimedValue !== undefined && claim.claimedValue !== null) {
    tags.push('HIGH_RISK_STAT');
  } else if (/\d+(?:\.\d+)?\s*(%|percent|billion|million|trillion|x|\$)/i.test(text)) {
    tags.push('HIGH_RISK_STAT');
  }
  if (/\b(according to|gartner|mckinsey|forrester|deloitte|pwc|harvard|stanford|report|study|survey|index)\b/i.test(text) || claim.sourceName) {
    tags.push('NAMED_SOURCE_CLAIM');
  }
  if (/\b(fastest|largest|most|best|#1|leading|only|never|always|every|unprecedented|guaranteed)\b/i.test(text) && !claim.sourceUrl) {
    tags.push('UNLINKED_SUPERLATIVE');
  }
  return tags.length > 0 ? tags : ['GENERAL_FACT'];
}

function auditClaim(claim, refYear) {
  const issues = [];
  let severity = 'NONE';
  let status = 'VERIFIED';
  const tags = classifyClaim(claim);
  let deltaPct = null;

  const setSeverity = (lvl) => {
    const rank = { NONE: 0, LOW: 1, MEDIUM: 2, HIGH: 3, CRITICAL: 4 };
    if (rank[lvl] > rank[severity]) severity = lvl;
  };

  // 1. Link integrity check
  if (claim.sourceUrl) {
    if (isPlaceholderUrl(claim.sourceUrl)) {
      issues.push('BROKEN_OR_PLACEHOLDER_LINK: placeholder URL (' + claim.sourceUrl + ')');
      setSeverity('CRITICAL');
      status = 'FAILED';
    } else if (claim.fetchFailed === true || (typeof claim.httpStatus === 'number' && claim.httpStatus >= 400)) {
      const code = typeof claim.httpStatus === 'number' ? 'HTTP ' + claim.httpStatus : 'fetch failed';
      issues.push('BROKEN_OR_PLACEHOLDER_LINK: ' + code + ' at ' + claim.sourceUrl);
      setSeverity('CRITICAL');
      status = 'FAILED';
    }
  } else if (tags.includes('NAMED_SOURCE_CLAIM') || tags.includes('HIGH_RISK_STAT')) {
    issues.push('MISSING_SOURCE_URL: high-risk or named-source claim has no citation link');
    setSeverity('MEDIUM');
    if (status === 'VERIFIED') status = 'UNVERIFIED';
  }

  // 2. Unlinked superlative check
  if (tags.includes('UNLINKED_SUPERLATIVE')) {
    issues.push('UNLINKED_SUPERLATIVE: absolute claim lacks supporting source URL');
    setSeverity('MEDIUM');
    if (status === 'VERIFIED') status = 'UNVERIFIED';
  }

  // 3. Numeric drift & unit mismatch check
  const hasClaimNum = typeof claim.claimedValue === 'number' && Number.isFinite(claim.claimedValue);
  const hasVerifiedNum = typeof claim.verifiedValue === 'number' && Number.isFinite(claim.verifiedValue);
  if (hasClaimNum && hasVerifiedNum) {
    const cUnit = normalizeUnit(claim.claimedUnit);
    const vUnit = normalizeUnit(claim.verifiedUnit);
    if (cUnit && vUnit && cUnit !== vUnit) {
      issues.push('CONTRADICTED_NUMBER: unit mismatch (claimed ' + claim.claimedValue + cUnit + ' vs verified ' + claim.verifiedValue + vUnit + ')');
      setSeverity('CRITICAL');
      status = 'FAILED';
    } else {
      const denom = Math.max(Math.abs(claim.verifiedValue), 0.0001);
      deltaPct = Math.round(((claim.claimedValue - claim.verifiedValue) / denom) * 1000) / 10;
      if (Math.abs(deltaPct) > 10) {
        issues.push(
          'CONTRADICTED_NUMBER: claimed ' + claim.claimedValue + (claim.claimedUnit || '') +
          ' vs verified ' + claim.verifiedValue + (claim.verifiedUnit || '') +
          ' (' + (deltaPct > 0 ? '+' : '') + deltaPct + '% drift)'
        );
        setSeverity('CRITICAL');
        status = 'FAILED';
      } else if (Math.abs(deltaPct) > 2) {
        issues.push('MINOR_ROUNDING_DRIFT: ' + (deltaPct > 0 ? '+' : '') + deltaPct + '% difference');
        setSeverity('LOW');
      }
    }
  } else if (hasClaimNum && !hasVerifiedNum && status === 'VERIFIED') {
    issues.push('UNVERIFIED_NUMBER: numeric figure not yet confirmed against a live source');
    setSeverity('MEDIUM');
    status = 'UNVERIFIED';
  }

  // 4. Quote fidelity check
  if (claim.claimedQuote && claim.sourceExcerpt) {
    const qNorm = normalizeTextForMatch(claim.claimedQuote);
    const sNorm = normalizeTextForMatch(claim.sourceExcerpt);
    if (qNorm.length >= 8 && !sNorm.includes(qNorm)) {
      issues.push('MISQUOTED_SOURCE: quoted wording not found verbatim in retrieved source excerpt');
      setSeverity('CRITICAL');
      status = 'FAILED';
    }
  }

  // 5. Stale data check
  const yearMatch = String(claim.text || '').match(/\b(20\d{2})\b/);
  const claimYear = typeof claim.sourceYear === 'number' ? claim.sourceYear : (yearMatch ? Number(yearMatch[1]) : null);
  if (claimYear && !claim.evergreen && refYear - claimYear >= 3) {
    tags.push('OUTDATED_YEAR');
    issues.push('STALE_DATA: data year ' + claimYear + ' is ' + (refYear - claimYear) + ' years behind ' + refYear);
    setSeverity('MEDIUM');
    if (status === 'VERIFIED') status = 'STALE';
  }

  // 6. Unverified explicit flag
  if (claim.verified === false && status === 'VERIFIED') {
    issues.push('UNVERIFIED_CLAIM: marked unverified or source could not confirm claim');
    setSeverity('HIGH');
    status = 'UNVERIFIED';
  }

  const penaltyMap = { NONE: 0, LOW: 4, MEDIUM: 12, HIGH: 22, CRITICAL: 32 };
  return {
    id: claim.id || 'C?',
    text: claim.text || '',
    tags,
    status,
    severity,
    penalty: penaltyMap[severity],
    claimedValue: hasClaimNum ? claim.claimedValue : null,
    claimedUnit: claim.claimedUnit || '',
    verifiedValue: hasVerifiedNum ? claim.verifiedValue : null,
    verifiedUnit: claim.verifiedUnit || '',
    deltaPct,
    sourceName: claim.sourceName || '',
    sourceUrl: claim.sourceUrl || '',
    sourceYear: claimYear,
    issues,
    suggestedFix: claim.suggestedFix || (
      status === 'FAILED'
        ? 'Replace with the verified figure/link or remove the unsupported claim before sending.'
        : status === 'STALE'
          ? 'Refresh with a ' + (refYear - 1) + '-' + refYear + ' source or explicitly label it as historical (' + claimYear + ').'
          : status === 'UNVERIFIED'
            ? 'Attach a primary source URL or soften wording to avoid stating an unverified fact.'
            : 'No change needed.'
    ),
  };
}

function runAudit(payload, refYear) {
  const docTitle = payload.documentTitle || 'Untitled Draft';
  const docType = payload.documentType || 'business-report';
  const claims = Array.isArray(payload.claims) ? payload.claims : [];
  if (claims.length === 0) {
    throw new Error('Input JSON must include a non-empty "claims" array.');
  }

  const results = claims.map((c, idx) => auditClaim({ id: c.id || 'C' + (idx + 1), ...c }, refYear));
  const totalPenalty = results.reduce((sum, r) => sum + r.penalty, 0);
  const trustScore = Math.max(0, Math.min(100, 100 - totalPenalty));

  const criticalFlags = results.filter((r) => r.severity === 'CRITICAL');
  const verifiedCount = results.filter((r) => r.status === 'VERIFIED').length;
  const staleCount = results.filter((r) => r.status === 'STALE').length;
  const failedCount = results.filter((r) => r.status === 'FAILED').length;
  const unverifiedCount = results.filter((r) => r.status === 'UNVERIFIED').length;

  let verdict = 'SAFE_TO_PUBLISH';
  if (criticalFlags.length > 0 || trustScore < 55) {
    verdict = 'DO_NOT_PUBLISH';
  } else if (trustScore < 85 || staleCount > 0 || unverifiedCount > 0) {
    verdict = 'REVISE_BEFORE_SENDING';
  }

  const rank = { CRITICAL: 4, HIGH: 3, MEDIUM: 2, LOW: 1, NONE: 0 };
  const topFindings = [...results]
    .filter((r) => r.issues.length > 0)
    .sort((a, b) => rank[b.severity] - rank[a.severity] || b.penalty - a.penalty)
    .slice(0, 3);

  return {
    documentTitle: docTitle,
    documentType: docType,
    referenceYear: refYear,
    verdict,
    trustScore,
    summary: {
      totalClaims: results.length,
      verifiedCount,
      failedCount,
      staleCount,
      unverifiedCount,
      criticalCount: criticalFlags.length,
    },
    topFindings,
    claims: results,
  };
}

function writeOutputs(report, outDir) {
  fs.mkdirSync(outDir, { recursive: true });

  const jsonPath = path.join(outDir, 'fact-audit.json');
  fs.writeFileSync(jsonPath, JSON.stringify(report, null, 2) + '\n', 'utf8');

  const csvHeaders = [
    'id', 'status', 'severity', 'tags', 'claimed_value', 'verified_value',
    'delta_pct', 'source_year', 'source_url', 'issues', 'suggested_fix', 'claim_text',
  ];
  const csvRows = [csvHeaders.join(',')];
  for (const r of report.claims) {
    csvRows.push([
      r.id,
      r.status,
      r.severity,
      r.tags.join('|'),
      r.claimedValue !== null ? r.claimedValue + r.claimedUnit : '',
      r.verifiedValue !== null ? r.verifiedValue + r.verifiedUnit : '',
      r.deltaPct !== null ? r.deltaPct : '',
      r.sourceYear || '',
      r.sourceUrl,
      r.issues.join(' ; '),
      r.suggestedFix,
      r.text,
    ].map(csvCell).join(','));
  }
  const csvPath = path.join(outDir, 'claims-ledger.csv');
  fs.writeFileSync(csvPath, csvRows.join('\n') + '\n', 'utf8');

  const mdLines = [
    '# Fact-Check Report: ' + report.documentTitle,
    '',
    '**VERDICT:** ' + BT + report.verdict + BT + ' | **TRUST SCORE:** ' + report.trustScore + '/100 | **VERIFIED:** ' + report.summary.verifiedCount + '/' + report.summary.totalClaims + ' | **CRITICAL:** ' + report.summary.criticalCount,
    '',
    '- Document type: ' + report.documentType,
    '- Reference year: ' + report.referenceYear,
    '- Failed: ' + report.summary.failedCount + ' | Stale: ' + report.summary.staleCount + ' | Unverified: ' + report.summary.unverifiedCount,
    '',
    '## Top Priority Fixes',
    '',
  ];
  if (report.topFindings.length === 0) {
    mdLines.push('- All audited claims passed verification with zero critical issues.');
  } else {
    for (const f of report.topFindings) {
      mdLines.push('- **[' + f.severity + '] ' + f.id + '** — ' + f.issues.join('; ') + ' -> Fix: ' + f.suggestedFix);
    }
  }
  mdLines.push('', '## Full Claims Ledger', '', '| ID | Status | Severity | Source | Primary Issue |', '| :--- | :--- | :--- | :--- | :--- |');
  for (const r of report.claims) {
    mdLines.push('| ' + r.id + ' | ' + r.status + ' | ' + r.severity + ' | ' + (r.sourceName || r.sourceUrl || 'None') + ' | ' + (r.issues[0] || 'Verified OK') + ' |');
  }
  const mdPath = path.join(outDir, 'fact-check-report.md');
  fs.writeFileSync(mdPath, mdLines.join('\n') + '\n', 'utf8');

  return { jsonPath, csvPath, mdPath };
}

function main() {
  const args = parseArgs(process.argv);
  if (!args.input) {
    console.error('Error: --input <claims.json> is required.');
    process.exit(1);
  }
  const payload = JSON.parse(fs.readFileSync(args.input, 'utf8'));
  const report = runAudit(payload, args.refYear);
  const paths = writeOutputs(report, args.outDir);

  console.log(
    'VERDICT: ' + report.verdict +
    ' | TRUST SCORE: ' + report.trustScore + '/100' +
    ' | VERIFIED: ' + report.summary.verifiedCount + '/' + report.summary.totalClaims +
    ' | CRITICAL FIXES: ' + report.summary.criticalCount
  );
  for (const f of report.topFindings) {
    console.log('- [' + f.severity + '] ' + f.id + ': ' + f.issues[0]);
  }
  console.log('Saved: ' + paths.mdPath + ', ' + paths.csvPath + ', ' + paths.jsonPath);
}

if (require.main === module) {
  main();
}

module.exports = { runAudit, auditClaim };
