#!/usr/bin/env node
/**
 * buffett-quick-screen.js — Zero-dependency Buffett & Munger 10-point quick stock screener.
 * Runs completely offline ($0.00). Requires Node >= 20 only when invoked locally.
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

function parseArgs(argv) {
  const args = {};
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--input' && argv[i + 1]) args.input = argv[++i];
    else if (argv[i] === '--out-dir' && argv[i + 1]) args.outDir = argv[++i];
  }
  return args;
}

export function runQuickScreen(input) {
  const netIncome = Number(input.netIncome ?? 0);
  const da = Number(input.depreciationAmortization ?? 0);
  const maintCapex = Number(input.maintenanceCapex ?? input.totalCapex ?? 0);
  const operatingCashFlow = Number(input.operatingCashFlow ?? netIncome + da);
  const ownerEarnings = Number(input.ownerEarnings ?? netIncome + da - maintCapex);
  const totalDebt = Number(input.totalDebt ?? 0);
  const cash = Number(input.cash ?? 0);
  const shares = Math.max(1e-9, Number(input.dilutedShares ?? 1));
  const currentPrice = Math.max(0.01, Number(input.currentPrice ?? 1));
  const roicPct = Number(input.roicPct ?? 0);
  const moatCount = Array.isArray(input.moatSources) ? input.moatSources.length : Number(input.moatCount ?? 0);

  const earningsQualityPct = netIncome > 0 ? Math.round((ownerEarnings / netIncome) * 1000) / 10 : 0;
  const debtToEarnings = ownerEarnings > 0 ? Math.round((totalDebt / ownerEarnings) * 100) / 100 : totalDebt > 0 ? 99 : 0;
  const capexToOcfPct = operatingCashFlow > 0 ? Math.round((maintCapex / operatingCashFlow) * 1000) / 10 : 100;

  const circlePassed = Boolean(input.inCircleOfCompetence);
  const fatalInversion = Boolean(input.fatalInversionRisk);

  const checks = [
    { id: 'simple_model', label: 'Simple predictable model', pass: circlePassed && Boolean(input.simpleBusinessModel) },
    { id: 'pricing_power', label: 'Pricing power (5%+)', pass: Boolean(input.pricingPower) },
    { id: 'moat_sources', label: '2+ durable moat sources', pass: moatCount >= 2 },
    { id: 'roic_hurdle', label: 'ROE/ROIC >= 15%', pass: roicPct >= 15 },
    { id: 'cash_quality', label: 'Owner Earnings >= 80% Net Income', pass: earningsQualityPct >= 80 },
    { id: 'debt_safety', label: 'Total Debt <= 4x Owner Earnings', pass: debtToEarnings <= 4 },
    { id: 'low_capex', label: 'Maint. CapEx <= 35% OCF', pass: capexToOcfPct <= 35 },
    { id: 'aligned_mgmt', label: 'Aligned capital allocation', pass: Boolean(input.alignedManagement) },
    { id: 'no_fatal_inversion', label: 'No fatal inversion risk', pass: !fatalInversion },
  ];

  const prePriceScore = checks.filter((c) => c.pass).length;
  const fairMultiple = prePriceScore >= 8 && roicPct >= 20 ? 20 : prePriceScore >= 6 && moatCount >= 2 ? 15 : 10;
  const intrinsicEquity = Math.max(0, ownerEarnings * fairMultiple + cash - totalDebt);
  const fairValuePerShare = Math.round((intrinsicEquity / shares) * 100) / 100;
  const buyBelow30Pct = Math.round(fairValuePerShare * 0.7 * 100) / 100;
  const marginOfSafetyPct =
    fairValuePerShare > 0 ? Math.round(((fairValuePerShare - currentPrice) / fairValuePerShare) * 1000) / 10 : -100;

  checks.push({ id: 'margin_of_safety', label: 'Price <= 70% fair value (30% MoS)', pass: currentPrice <= buyBelow30Pct });
  const score = checks.filter((c) => c.pass).length;

  let verdict = 'WATCHLIST_WAIT';
  if (!circlePassed || fatalInversion || debtToEarnings > 6 || score <= 5) verdict = 'KILL_TOO_HARD_OR_TRAP';
  else if (score >= 8) verdict = 'INVESTIGATE_DEEP';

  const flags = [];
  if (!circlePassed) flags.push('Outside Circle of Competence — belongs in the Too Hard pile.');
  if (fatalInversion) flags.push('Fatal Munger inversion risk flagged (existential or governance threat).');
  if (debtToEarnings > 4) flags.push(`Elevated leverage: Debt is ${debtToEarnings}x Owner Earnings (hurdle <= 4x).`);
  if (earningsQualityPct < 80) flags.push(`Weak cash conversion: Owner Earnings are ${earningsQualityPct}% of Net Income.`);
  if (currentPrice > buyBelow30Pct) flags.push(`Insufficient Margin of Safety: ${marginOfSafetyPct}% vs 30% target (buy below $${buyBelow30Pct}).`);
  if (roicPct < 15) flags.push(`Sub-hurdle capital efficiency: ROIC ${roicPct}% (< 15%).`);

  return {
    ticker: input.ticker || 'UNKNOWN',
    verdict,
    score,
    maxScore: 10,
    ownerEarnings: Math.round(ownerEarnings * 100) / 100,
    earningsQualityPct,
    debtToEarnings,
    capexToOcfPct,
    fairMultiple,
    fairValuePerShare,
    buyBelow30Pct,
    currentPrice,
    marginOfSafetyPct,
    checks,
    inversionFlags: flags.slice(0, 3),
  };
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  if (!args.input) {
    console.error('Usage: node scripts/buffett-quick-screen.js --input <candidate.json> [--out-dir ./buffett-screen-output]');
    process.exit(1);
  }
  const input = JSON.parse(fs.readFileSync(path.resolve(args.input), 'utf8'));
  const result = runQuickScreen(input);

  if (args.outDir) {
    const dir = path.resolve(args.outDir);
    fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, 'quick-screen.json'), JSON.stringify(result, null, 2) + '\n', 'utf8');
    const md = [
      `# 5-Minute Buffett & Munger Screen — ${result.ticker}`,
      '',
      `- **Verdict:** \`${result.verdict}\` (**${result.score}/${result.maxScore}**)`,
      `- **Owner Earnings:** $${result.ownerEarnings.toLocaleString()} (${result.earningsQualityPct}% of Net Income)`,
      `- **Debt / Owner Earnings:** ${result.debtToEarnings}x`,
      `- **Est. Fair Value (${result.fairMultiple}x):** $${result.fairValuePerShare} | **30% Buy-Below:** $${result.buyBelow30Pct} | **Current:** $${result.currentPrice} (${result.marginOfSafetyPct}% MoS)`,
      '',
      '## Top Inversion Flags',
      ...(result.inversionFlags.length ? result.inversionFlags.map((f) => `- ${f}`) : ['- None triggered. Proceed to full 10-year Owner Earnings DCF.']),
    ].join('\n');
    fs.writeFileSync(path.join(dir, 'quick-screen-memo.md'), md + '\n', 'utf8');
  }
  console.log(JSON.stringify(result, null, 2));
}

const isDirect = process.argv[1] && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url));
if (isDirect) main();
