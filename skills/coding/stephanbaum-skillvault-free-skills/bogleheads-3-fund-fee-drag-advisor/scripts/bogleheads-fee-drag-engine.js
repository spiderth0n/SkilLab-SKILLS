#!/usr/bin/env node
/**
 * bogleheads-fee-drag-engine.js — Zero-dependency Bogleheads 3-fund & fee-drag calculator.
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

function clamp(value, min, max) {
  return Math.max(min, Math.min(max, value));
}

function round2(n) {
  return Math.round(n * 100) / 100;
}

function round1(n) {
  return Math.round(n * 10) / 10;
}

function futureValue(principal, monthlyContribution, annualReturnPct, annualFeePct, years) {
  const months = Math.max(1, Math.round(years * 12));
  const monthlyRate = (annualReturnPct - annualFeePct) / 100 / 12;
  if (Math.abs(monthlyRate) < 1e-12) {
    return principal + monthlyContribution * months;
  }
  const growth = Math.pow(1 + monthlyRate, months);
  return principal * growth + monthlyContribution * ((growth - 1) / monthlyRate);
}

export function runBogleheadsAudit(input) {
  const balance = Math.max(0, Number(input.currentBalanceUsd ?? 0));
  const monthlyContribution = Math.max(0, Number(input.monthlyContributionUsd ?? 0));
  const horizonYears = Math.max(1, Number(input.horizonYears ?? 25));
  const grossReturnPct = Number(input.expectedGrossReturnPct ?? 7.0);
  const currentExpenseRatioPct = Math.max(0, Number(input.currentExpenseRatioPct ?? 0));
  const advisorFeePct = Math.max(0, Number(input.advisorFeePct ?? 0));
  const indexFeePct = Math.max(0, Number(input.indexFeePct ?? 0.04));
  const age = clamp(Number(input.age ?? 35), 18, 95);
  const riskProfile = String(input.riskProfile ?? 'balanced').toLowerCase();
  const riskOffset = riskProfile === 'aggressive' ? 20 : riskProfile === 'conservative' ? 0 : 10;
  const usEquityShare = clamp(Number(input.usEquitySharePct ?? 70) / 100, 0.5, 0.9);

  const totalCurrentFeePct = round2(currentExpenseRatioPct + advisorFeePct);
  const totalContributions = round2(balance + monthlyContribution * Math.round(horizonYears * 12));
  const projectedWithCurrentFeesUsd = round2(
    futureValue(balance, monthlyContribution, grossReturnPct, totalCurrentFeePct, horizonYears),
  );
  const projectedWithIndexUsd = round2(
    futureValue(balance, monthlyContribution, grossReturnPct, indexFeePct, horizonYears),
  );
  const wealthLostToFeesUsd = round2(Math.max(0, projectedWithIndexUsd - projectedWithCurrentFeesUsd));
  const indexNetGains = Math.max(1e-9, projectedWithIndexUsd - totalContributions);
  const pctGainsEatenByFees =
    projectedWithIndexUsd > totalContributions ? round1((wealthLostToFeesUsd / indexNetGains) * 100) : 0;

  const bondPct = round1(clamp(age - riskOffset, 0, 70));
  const equityPct = round1(100 - bondPct);
  const usStockPct = round1(equityPct * usEquityShare);
  const intlStockPct = round1(equityPct - usStockPct);

  const cur = input.currentAllocationPct ?? {};
  const curUs = Number(cur.usStockPct ?? 0);
  const curIntl = Number(cur.intlStockPct ?? 0);
  const curBond = Number(cur.bondPct ?? 0);

  const hasCurrentAlloc = curUs + curIntl + curBond > 0;
  const drifts = hasCurrentAlloc
    ? {
        usStockPct: round1(curUs - usStockPct),
        intlStockPct: round1(curIntl - intlStockPct),
        bondPct: round1(curBond - bondPct),
      }
    : { usStockPct: 0, intlStockPct: 0, bondPct: 0 };

  const maxDriftPct = hasCurrentAlloc
    ? round1(Math.max(Math.abs(drifts.usStockPct), Math.abs(drifts.intlStockPct), Math.abs(drifts.bondPct)))
    : 0;

  const rebalanceTrades = [
    {
      bucket: 'US Total Stock Market',
      targetPct: usStockPct,
      currentPct: hasCurrentAlloc ? curUs : null,
      targetUsd: round2((balance * usStockPct) / 100),
      deltaUsd: hasCurrentAlloc ? round2((balance * (usStockPct - curUs)) / 100) : null,
    },
    {
      bucket: 'International Total Stock Market',
      targetPct: intlStockPct,
      currentPct: hasCurrentAlloc ? curIntl : null,
      targetUsd: round2((balance * intlStockPct) / 100),
      deltaUsd: hasCurrentAlloc ? round2((balance * (intlStockPct - curIntl)) / 100) : null,
    },
    {
      bucket: 'Total Bond Market',
      targetPct: bondPct,
      currentPct: hasCurrentAlloc ? curBond : null,
      targetUsd: round2((balance * bondPct) / 100),
      deltaUsd: hasCurrentAlloc ? round2((balance * (bondPct - curBond)) / 100) : null,
    },
  ];

  let verdict = 'BOGLEHEAD_GOLD_STANDARD';
  if (pctGainsEatenByFees >= 15 || totalCurrentFeePct >= 0.75) {
    verdict = 'URGENT_FEE_BLEED';
  } else if (maxDriftPct >= 5 || totalCurrentFeePct >= 0.25) {
    verdict = 'OPTIMIZE_AND_REBALANCE';
  }

  const topActions = [];
  if (totalCurrentFeePct > indexFeePct + 0.1) {
    topActions.push(
      `Cut blended fees from ${totalCurrentFeePct}% to ~${indexFeePct}% to reclaim $${wealthLostToFeesUsd.toLocaleString()} over ${horizonYears} years.`,
    );
  }
  if (advisorFeePct > 0) {
    topActions.push(
      `Audit your ${advisorFeePct}% AUM advisor fee — consider fee-only fiduciary advice billed hourly or flat.`,
    );
  }
  if (hasCurrentAlloc && maxDriftPct >= 5) {
    topActions.push(
      `Rebalance ${maxDriftPct}pp max drift using new contributions first (or tax-advantaged accounts) to avoid unnecessary capital gains.`,
    );
  }
  if (topActions.length === 0) {
    topActions.push('Keep automating monthly contributions and check allocation drift once per year.');
  }

  return {
    verdict,
    horizonYears,
    expectedGrossReturnPct: grossReturnPct,
    totalCurrentFeePct,
    indexFeePct,
    totalContributionsUsd: totalContributions,
    projectedWithCurrentFeesUsd,
    projectedWithIndexUsd,
    wealthLostToFeesUsd,
    pctGainsEatenByFees,
    targetAllocation: { usStockPct, intlStockPct, bondPct },
    maxDriftPct,
    rebalanceTrades,
    topActions: topActions.slice(0, 3),
  };
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  if (!args.input) {
    console.error('Usage: node scripts/bogleheads-fee-drag-engine.js --input <portfolio.json> [--out-dir ./bogleheads-output]');
    process.exit(1);
  }
  const input = JSON.parse(fs.readFileSync(path.resolve(args.input), 'utf8'));
  const result = runBogleheadsAudit(input);

  if (args.outDir) {
    const dir = path.resolve(args.outDir);
    fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, 'bogleheads-audit.json'), JSON.stringify(result, null, 2) + '\n', 'utf8');
    const tradeLines = result.rebalanceTrades.map((t) => {
      const action = t.deltaUsd === null ? 'Target' : t.deltaUsd >= 0 ? `BUY +$${t.deltaUsd.toLocaleString()}` : `TRIM -$${Math.abs(t.deltaUsd).toLocaleString()}`;
      return `| ${t.bucket} | ${t.targetPct}% | $${t.targetUsd.toLocaleString()} | ${action} |`;
    });
    const md = [
      '# Bogleheads 3-Fund & Fee-Drag Memo',
      '',
      `- **Verdict:** \`${result.verdict}\``,
      `- **Current Fee vs Index:** ${result.totalCurrentFeePct}% vs ${result.indexFeePct}%`,
      `- **Projected (${result.horizonYears} yrs):** $${result.projectedWithCurrentFeesUsd.toLocaleString()} vs $${result.projectedWithIndexUsd.toLocaleString()}`,
      `- **Wealth Lost to Fees:** $${result.wealthLostToFeesUsd.toLocaleString()} (${result.pctGainsEatenByFees}% of net gains eaten)`,
      `- **Target 3-Fund Split:** US ${result.targetAllocation.usStockPct}% / Intl ${result.targetAllocation.intlStockPct}% / Bonds ${result.targetAllocation.bondPct}%`,
      '',
      '| Bucket | Target % | Target USD | Rebalance Move |',
      '| :--- | :---: | :---: | :--- |',
      ...tradeLines,
      '',
      '## Top Actions',
      ...result.topActions.map((a) => `- ${a}`),
    ].join('\n');
    fs.writeFileSync(path.join(dir, 'bogleheads-memo.md'), md + '\n', 'utf8');
  }
  console.log(JSON.stringify(result, null, 2));
}

const isDirect = process.argv[1] && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url));
if (isDirect) main();
