#!/usr/bin/env node
/**
 * analyze-ad-swipe.js — Deterministic Meta Ad Library longevity scorer & hook classifier.
 * Usage:
 *   node scripts/analyze-ad-swipe.js --input ads-raw.json [--out-dir ./meta-ad-spy-output] [--as-of YYYY-MM-DD]
 */
import fs from 'node:fs';
import path from 'node:path';

function parseArgs(argv) {
  const args = { outDir: './meta-ad-spy-output', asOf: new Date().toISOString().slice(0, 10) };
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

function classifyHookAngle(text) {
  const t = String(text || '').toLowerCase();
  if (/(\bvs\b|unlike|better than|compared to|switch from|ditch your)/.test(t)) return 'Comparison';
  if (/(\d+%|\$\d+ off|bogo|free shipping|bundle|limited time|save \$|sale)/.test(t)) return 'Offer/Discount';
  if (/(tired of|stop wasting|struggling|hate when|why your|broken|pain|leaky|fix )/.test(t)) return 'Pain';
  if (/(\d[\d,]*\+? (customers|reviews|sold|buyers)|★|star|rated #1|trusted by)/.test(t)) return 'Social Proof';
  if (/(doctor|dermatologist|engineer|lab-tested|patented|clinical|certified|studied)/.test(t)) return 'Authority';
  if (/(secret|nobody tells you|here is why|what happens when|\?)/.test(t)) return 'Curiosity';
  return 'Product Demo';
}

function computeDaysActive(startDateStr, asOfDate) {
  if (!startDateStr) return 1;
  const startMs = Date.parse(startDateStr);
  const endMs = Date.parse(asOfDate);
  if (!Number.isFinite(startMs) || !Number.isFinite(endMs)) return 1;
  return Math.max(1, Math.round((endMs - startMs) / 86400000));
}

function getLongevityTier(days, isActive) {
  if (!isActive) return 'Inactive / Ended';
  if (days >= 90) return 'Evergreen Winner (90d+)';
  if (days >= 30) return 'Proven Scaler (30–89d)';
  if (days >= 14) return 'Early Traction (14–29d)';
  return 'Fresh Test (<14d)';
}

function normalizeUrlDomain(raw) {
  if (!raw || typeof raw !== 'string') return '';
  try {
    return new URL(raw.startsWith('http') ? raw : `https://${raw}`).hostname.replace(/^www\./i, '');
  } catch {
    return '';
  }
}

function main() {
  const args = parseArgs(process.argv);
  if (!args.input) {
    console.error('Usage: node scripts/analyze-ad-swipe.js --input <ads.json> [--out-dir ./meta-ad-spy-output] [--as-of YYYY-MM-DD]');
    process.exit(1);
  }

  const raw = JSON.parse(fs.readFileSync(args.input, 'utf8'));
  const rows = Array.isArray(raw) ? raw : Array.isArray(raw.ads) ? raw.ads : Array.isArray(raw.results) ? raw.results : [];
  if (rows.length === 0) {
    throw new Error('Input JSON contained zero ad records.');
  }

  const deduped = new Map();
  for (const item of rows) {
    const headline = String(item.headline || item.title || '').trim();
    const primaryText = String(item.primaryText || item.body || item.ad_creative_body || '').trim();
    const advertiser = String(item.advertiser || item.page_name || 'Unknown Brand').trim();
    const signature = `${advertiser.toLowerCase()}::${headline.toLowerCase()}::${primaryText.slice(0, 80).toLowerCase()}`;

    const isActive = item.isActive !== false;
    const daysActive = computeDaysActive(item.startDate || item.ad_delivery_start_time, args.asOf);
    const hookAngle = classifyHookAngle(`${headline} ${primaryText} ${item.transcript || ''}`);
    const format = String(item.format || item.mediaType || 'Static').trim();
    const landingUrl = String(item.landingUrl || item.link_url || '').trim();
    const landingDomain = normalizeUrlDomain(landingUrl);
    const longevityScore = Math.min(100, Math.round((isActive ? 20 : 0) + Math.min(60, daysActive * 0.6) + (format.toLowerCase().includes('video') ? 10 : 5) + (landingUrl ? 10 : 0)));

    const existing = deduped.get(signature);
    if (existing) {
      existing.variantCount += 1;
      existing.daysActive = Math.max(existing.daysActive, daysActive);
      existing.longevityScore = Math.max(existing.longevityScore, longevityScore);
    } else {
      deduped.set(signature, {
        adId: String(item.adId || item.id || `ad-${deduped.size + 1}`),
        advertiser,
        format,
        hookAngle,
        daysActive,
        isActive,
        longevityTier: getLongevityTier(daysActive, isActive),
        longevityScore,
        variantCount: 1,
        headline: headline || '(No headline)',
        hookLine: (primaryText.split(/\r?\n/)[0] || '').slice(0, 140),
        cta: String(item.cta || 'Learn More').trim(),
        landingDomain,
        landingUrl,
      });
    }
  }

  const ranked = [...deduped.values()].sort(
    (a, b) => b.longevityScore - a.longevityScore || b.daysActive - a.daysActive || b.variantCount - a.variantCount,
  );

  const hookCounts = {};
  const formatCounts = {};
  for (const r of ranked) {
    hookCounts[r.hookAngle] = (hookCounts[r.hookAngle] || 0) + 1;
    formatCounts[r.format] = (formatCounts[r.format] || 0) + 1;
  }

  fs.mkdirSync(args.outDir, { recursive: true });

  const csvHeaders = [
    'Rank',
    'Ad_ID',
    'Advertiser',
    'Score',
    'Days_Active',
    'Longevity_Tier',
    'Variants',
    'Format',
    'Hook_Angle',
    'Headline',
    'Hook_Line',
    'CTA',
    'Landing_Domain',
    'Landing_URL',
  ];
  const csvLines = [
    csvHeaders.join(','),
    ...ranked.map((r, idx) =>
      [
        idx + 1,
        r.adId,
        r.advertiser,
        r.longevityScore,
        r.daysActive,
        r.longevityTier,
        r.variantCount,
        r.format,
        r.hookAngle,
        r.headline,
        r.hookLine,
        r.cta,
        r.landingDomain,
        r.landingUrl,
      ]
        .map(escapeCsv)
        .join(','),
    ),
  ];
  fs.writeFileSync(path.join(args.outDir, 'winning-ads-ranked.csv'), csvLines.join('\n') + '\n', 'utf8');

  const topHooks = Object.entries(hookCounts)
    .sort((a, b) => b[1] - a[1])
    .map(([k, v]) => `- **${k}:** ${v} unique creative(s)`);
  const topFormats = Object.entries(formatCounts)
    .sort((a, b) => b[1] - a[1])
    .map(([k, v]) => `- **${k}:** ${v} creative(s)`);

  const md = [
    `# Meta Ad Library Competitive Swipe Brief (As of ${args.asOf})`,
    '',
    `- **Raw Ads Analyzed:** ${rows.length}`,
    `- **Unique Creatives (Deduplicated):** ${ranked.length}`,
    `- **Evergreen Winners (90d+ Active):** ${ranked.filter((r) => r.daysActive >= 90 && r.isActive).length}`,
    '',
    '## Top Winning Creatives by Longevity Score',
    '',
    '| Rank | Advertiser | Days Active | Score | Format | Hook Angle | Headline |',
    '| :---: | :--- | ---: | ---: | :--- | :--- | :--- |',
    ...ranked.slice(0, 10).map(
      (r, idx) =>
        `| ${idx + 1} | ${r.advertiser} | ${r.daysActive}d | ${r.longevityScore}/100 | ${r.format} | ${r.hookAngle} | ${r.headline.slice(0, 56)} |`,
    ),
    '',
    '## Hook Angle Distribution',
    ...topHooks,
    '',
    '## Creative Format Mix',
    ...topFormats,
    '',
  ].join('\n');
  fs.writeFileSync(path.join(args.outDir, 'ad-swipe-brief.md'), md, 'utf8');

  const summary = {
    asOf: args.asOf,
    rawCount: rows.length,
    uniqueCount: ranked.length,
    evergreenCount: ranked.filter((r) => r.daysActive >= 90 && r.isActive).length,
    hookCounts,
    formatCounts,
    topAds: ranked.slice(0, 5),
  };
  fs.writeFileSync(path.join(args.outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n', 'utf8');

  console.log(`Ranked ${ranked.length} unique creatives from ${rows.length} ads -> ${args.outDir}`);
}

main();
