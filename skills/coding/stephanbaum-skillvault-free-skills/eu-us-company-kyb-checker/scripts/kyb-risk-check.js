#!/usr/bin/env node
/**
 * kyb-risk-check.js — Deterministic EU & US KYB verification scorer & register exporter.
 * Usage:
 *   node scripts/kyb-risk-check.js --input kyb-raw.json [--out-dir ./kyb-check-output] [--as-of YYYY-MM-DD]
 */
import fs from 'node:fs';
import path from 'node:path';

function parseArgs(argv) {
  const args = { outDir: './kyb-check-output', asOf: new Date().toISOString().slice(0, 10) };
  for (let i = 2; i < argv.length; i++) {
    const k = argv[i];
    const v = argv[i + 1];
    if (k === '--input' && v) {
      args.input = v;
      i++;
    } else if (k === '--out-dir' && v) {
      args.outDir = v;
      i++;
    } else if (k === '--as-of' && v) {
      args.asOf = v;
      i++;
    }
  }
  return args;
}

function escapeCsv(value) {
  const s = String(value ?? '');
  return /[",\r\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}

function normalizeName(name) {
  return String(name || '')
    .toLowerCase()
    .replace(/\b(inc|llc|ltd|limited|gmbh|ug|ag|corp|corporation|co|sas|bv|sarl)\b\.?/g, ' ')
    .replace(/[^a-z0-9]+/g, ' ')
    .trim();
}

function namesMatch(trading, legal) {
  const a = normalizeName(trading);
  const b = normalizeName(legal);
  if (!a || !b) return 'UNCONFIRMED';
  if (a === b || a.includes(b) || b.includes(a)) return 'MATCH';
  const tokensA = new Set(a.split(' ').filter(Boolean));
  const overlap = b.split(' ').filter((w) => tokensA.has(w)).length;
  return overlap > 0 ? 'PARTIAL' : 'MISMATCH';
}

function daysBetween(dateStr, asOfStr) {
  if (!dateStr || dateStr === 'Unconfirmed') return null;
  const start = Date.parse(dateStr);
  const end = Date.parse(asOfStr);
  if (!Number.isFinite(start) || !Number.isFinite(end)) return null;
  return Math.max(0, Math.round((end - start) / 86400000));
}

function evaluateEntity(entity, asOfStr) {
  const flags = [];
  let score = 50;

  const statusRaw = String(entity.status || 'Unconfirmed').trim();
  const statusLower = statusRaw.toLowerCase();
  let isInactive = false;

  if (/(dissolv|liquidat|struck|inactive|revok|cancel|bankrupt)/.test(statusLower)) {
    isInactive = true;
    score -= 45;
    flags.push(`CRITICAL: Registry status is "${statusRaw}"`);
  } else if (/(active|good standing|eingetragen|live)/.test(statusLower)) {
    score += 25;
  } else {
    flags.push('Registry standing unconfirmed');
  }

  const regNum = String(entity.registrationNumber || '').trim();
  if (regNum && regNum.toLowerCase() !== 'unconfirmed') {
    score += 10;
  } else {
    score -= 10;
    flags.push('Missing official registration number');
  }

  const ageDays = daysBetween(entity.incorporationDate, asOfStr);
  if (ageDays === null) {
    flags.push('Incorporation date unconfirmed');
  } else if (ageDays < 180) {
    score -= 18;
    flags.push(`New entity (<180d old: ${ageDays} days)`);
  } else if (ageDays >= 730) {
    score += 10;
  } else {
    score += 5;
  }

  const vatNumber = String(entity.vatNumber || '').trim();
  const vatStatus = String(entity.vatStatus || (vatNumber ? 'UNCONFIRMED' : 'NOT_APPLICABLE')).toUpperCase();
  if (vatStatus === 'VALID') {
    score += 10;
  } else if (vatStatus === 'INVALID') {
    score -= 25;
    flags.push(`Invalid EU VAT VIES ID (${vatNumber || 'missing'})`);
  } else if (vatNumber && vatStatus === 'UNCONFIRMED') {
    flags.push('EU VAT ID supplied but VIES check unconfirmed');
  }

  const nameMatch = namesMatch(entity.tradingName || entity.legalName, entity.legalName);
  if (nameMatch === 'MISMATCH') {
    score -= 15;
    flags.push(`Trading name "${entity.tradingName}" diverges from legal name "${entity.legalName}"`);
  } else if (nameMatch === 'MATCH') {
    score += 5;
  }

  score = Math.max(0, Math.min(100, score));

  let disposition = 'REVIEW';
  if (isInactive || vatStatus === 'INVALID' || score < 45) {
    disposition = 'HOLD';
  } else if (score >= 75 && flags.length === 0) {
    disposition = 'PASS';
  }

  return {
    tradingName: entity.tradingName || entity.legalName || 'Unknown Entity',
    legalName: entity.legalName || 'Unconfirmed',
    jurisdiction: entity.jurisdiction || 'Unconfirmed',
    registrationNumber: regNum || 'Unconfirmed',
    status: statusRaw,
    incorporationDate: entity.incorporationDate || 'Unconfirmed',
    ageDays,
    vatNumber: vatNumber || 'N/A',
    vatStatus,
    nameMatch,
    kybScore: score,
    disposition,
    flags,
    sourceUrl: entity.sourceUrl || '',
  };
}

function main() {
  const args = parseArgs(process.argv);
  if (!args.input) {
    console.error('Usage: node scripts/kyb-risk-check.js --input <kyb.json> [--out-dir ./kyb-check-output] [--as-of YYYY-MM-DD]');
    process.exit(1);
  }

  const raw = JSON.parse(fs.readFileSync(args.input, 'utf8'));
  const entities = Array.isArray(raw) ? raw : Array.isArray(raw.entities) ? raw.entities : Array.isArray(raw.companies) ? raw.companies : [];
  if (entities.length === 0) {
    throw new Error('Input JSON contained zero company records.');
  }

  const evaluated = entities.map((e) => evaluateEntity(e, args.asOf));
  fs.mkdirSync(args.outDir, { recursive: true });

  const csvHeaders = [
    'Trading_Name',
    'Legal_Name',
    'Jurisdiction',
    'Reg_Number',
    'Standing_Status',
    'Incorporation_Date',
    'Age_Days',
    'VAT_Number',
    'VAT_VIES_Status',
    'Name_Match',
    'KYB_Score',
    'Disposition',
    'Flags',
  ];
  const csvRows = [
    csvHeaders.join(','),
    ...evaluated.map((r) =>
      [
        r.tradingName,
        r.legalName,
        r.jurisdiction,
        r.registrationNumber,
        r.status,
        r.incorporationDate,
        r.ageDays ?? 'Unconfirmed',
        r.vatNumber,
        r.vatStatus,
        r.nameMatch,
        r.kybScore,
        r.disposition,
        r.flags.join(' | '),
      ]
        .map(escapeCsv)
        .join(','),
    ),
  ];
  fs.writeFileSync(path.join(args.outDir, 'kyb-register.csv'), csvRows.join('\n') + '\n', 'utf8');

  const md = [
    `# EU & US KYB Verification Card (As of ${args.asOf})`,
    '',
    `- **Entities Checked:** ${evaluated.length}`,
    `- **PASS:** ${evaluated.filter((r) => r.disposition === 'PASS').length} · **REVIEW:** ${evaluated.filter((r) => r.disposition === 'REVIEW').length} · **HOLD:** ${evaluated.filter((r) => r.disposition === 'HOLD').length}`,
    '',
    '| Entity | Jurisdiction | Reg # | Status | VAT VIES | Score | Disposition |',
    '| :--- | :--- | :--- | :--- | :--- | ---: | :---: |',
    ...evaluated.map(
      (r) =>
        `| ${r.legalName} | ${r.jurisdiction} | ${r.registrationNumber} | ${r.status} | ${r.vatStatus} | ${r.kybScore}/100 | **${r.disposition}** |`,
    ),
    '',
    '## Flagged Exceptions & Review Notes',
    ...evaluated.flatMap((r) =>
      r.flags.length > 0
        ? [`### ${r.tradingName} (${r.disposition})`, ...r.flags.map((f) => `- ${f}`), '']
        : [],
    ),
  ].join('\n');
  fs.writeFileSync(path.join(args.outDir, 'kyb-verification-card.md'), md, 'utf8');

  fs.writeFileSync(
    path.join(args.outDir, 'kyb-report.json'),
    JSON.stringify({ asOf: args.asOf, summary: { total: evaluated.length }, entities: evaluated }, null, 2) + '\n',
    'utf8',
  );

  console.log(`Evaluated ${evaluated.length} entities -> ${args.outDir}`);
}

main();
