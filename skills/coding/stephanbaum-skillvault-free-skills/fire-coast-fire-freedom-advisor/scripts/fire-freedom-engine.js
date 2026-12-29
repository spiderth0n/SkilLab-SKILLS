#!/usr/bin/env node
/**
 * fire-freedom-engine.js — Zero-dependency FIRE, Coast-FIRE & SWR Freedom Calculator.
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

function round0(n) {
  return Math.round(n);
}

function round1(n) {
  return Math.round(n * 10) / 10;
}

function round2(n) {
  return Math.round(n * 100) / 100;
}

function escapeCsv(v) {
  const s = String(v ?? '');
  return /[",\r\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
}

function simulateMonthsToTarget(startBalance, monthlyContribution, annualRealReturnPct, targetBalance) {
  if (startBalance >= targetBalance) return 0;
  const monthlyRate = Math.pow(1 + annualRealReturnPct / 100, 1 / 12) - 1;
  if (monthlyContribution <= 0 && (startBalance <= 0 || monthlyRate <= 0)) return null;
  let bal = startBalance;
  const maxMonths = 60 * 12;
  for (let m = 1; m <= maxMonths; m++) {
    bal = bal * (1 + monthlyRate) + monthlyContribution;
    if (bal >= targetBalance) return m;
  }
  return null;
}

export function runFireFreedomPlan(input) {
  const currentAge = Math.max(18, Math.min(85, Number(input.currentAge ?? 32)));
  const targetAge = Math.max(currentAge + 1, Math.min(90, Number(input.targetAge ?? 55)));
  const annualSpend = Math.max(1000, Number(input.annualSpendingUsd ?? 60000));
  const annualIncome = Math.max(0, Number(input.annualNetIncomeUsd ?? annualSpend * 1.4));
  const portfolio = Math.max(0, Number(input.currentPortfolioUsd ?? 0));
  const cashBuffer = Math.max(0, Number(input.liquidCashUsd ?? 0));
  const monthlyContrib =
    input.monthlyContributionUsd !== undefined
      ? Number(input.monthlyContributionUsd)
      : (annualIncome - annualSpend) / 12;
  const realReturnPct = Math.max(0, Math.min(12, Number(input.expectedRealReturnPct ?? 5.0)));

  const savingsRatePct = annualIncome > 0 ? round1(((monthlyContrib * 12) / annualIncome) * 100) : 0;
  const yearsToTargetAge = targetAge - currentAge;

  const scenarios = [
    { id: 'LEAN', label: 'Lean FIRE (0.8x spend)', annualSpend: round0(annualSpend * 0.8) },
    { id: 'REGULAR', label: 'Regular FIRE (1.0x spend)', annualSpend: round0(annualSpend) },
    { id: 'FAT', label: 'Fat FIRE (1.5x spend)', annualSpend: round0(annualSpend * 1.5) },
  ].map((s) => {
    const fireAt4 = round0(s.annualSpend / 0.04);
    const fireAt35 = round0(s.annualSpend / 0.035);
    const months4 = simulateMonthsToTarget(portfolio, monthlyContrib, realReturnPct, fireAt4);
    const years4 = months4 === null ? null : round1(months4 / 12);
    return {
      ...s,
      fireNumber4Pct: fireAt4,
      fireNumber35Pct: fireAt35,
      yearsToFire4Pct: years4,
      progressPct4Pct: round1(Math.min(200, (portfolio / fireAt4) * 100)),
    };
  });

  const regular4 = scenarios[1].fireNumber4Pct;
  const regular35 = scenarios[1].fireNumber35Pct;
  const coastFireToday = round0(regular4 / Math.pow(1 + realReturnPct / 100, yearsToTargetAge));
  const coastProgressPct = round1(Math.min(200, (portfolio / Math.max(1, coastFireToday)) * 100));
  const coastAchieved = portfolio >= coastFireToday;

  const baristaAnnualGap = round0(Math.max(0, annualSpend - portfolio * 0.035));
  const baseMonths = simulateMonthsToTarget(portfolio, monthlyContrib, realReturnPct, regular4);
  const yearsToFire = baseMonths === null ? null : round1(baseMonths / 12);
  const freedomAge = yearsToFire === null ? null : round1(currentAge + yearsToFire);

  const boostedMonthly = monthlyContrib + (annualIncome * 0.05) / 12;
  const boostedMonths = simulateMonthsToTarget(portfolio, boostedMonthly, realReturnPct, regular4);
  const boostedYears = boostedMonths === null ? null : round1(boostedMonths / 12);
  const yearsShavedPlus5Pct =
    yearsToFire !== null && boostedYears !== null ? round1(Math.max(0, yearsToFire - boostedYears)) : null;

  const recommendedCashBuffer = round0(annualSpend * 2);
  const cashBufferMonths = round1((cashBuffer / (annualSpend / 12)));
  const cashBufferStatus = cashBufferMonths >= 24 ? 'PASS_24MO_READY' : cashBufferMonths >= 12 ? 'PARTIAL_12_23MO' : 'LOW_UNDER_12MO';

  let verdict = 'BOOST_SAVINGS_RATE';
  if (portfolio >= regular4) {
    verdict = 'FIRE_READY_NOW';
  } else if (monthlyContrib <= 0 && !coastAchieved) {
    verdict = 'SPENDING_GAP_ALERT';
  } else if (coastAchieved) {
    verdict = 'COAST_FIRE_ACHIEVED';
  } else if (yearsToFire !== null && yearsToFire <= yearsToTargetAge && savingsRatePct >= 25) {
    verdict = 'FAST_TRACK_ON_PACE';
  }

  return {
    verdict,
    inputs: {
      currentAge,
      targetAge,
      annualSpendUsd: round0(annualSpend),
      annualNetIncomeUsd: round0(annualIncome),
      currentPortfolioUsd: round0(portfolio),
      liquidCashUsd: round0(cashBuffer),
      monthlyContributionUsd: round0(monthlyContrib),
      expectedRealReturnPct: round2(realReturnPct),
    },
    savingsRatePct,
    regularFire4Pct: regular4,
    regularFire35Pct: regular35,
    coastFireNumberToday: coastFireToday,
    coastProgressPct,
    coastAchieved,
    baristaAnnualIncomeGap: baristaAnnualGap,
    yearsToFire,
    freedomAge,
    yearsShavedWithPlus5PctSavings: yearsShavedPlus5Pct,
    cashBuffer: {
      recommended24MoUsd: recommendedCashBuffer,
      monthsCovered: cashBufferMonths,
      status: cashBufferStatus,
    },
    scenarios,
    disclaimer: 'Educational calculator only — not registered financial, retirement, or tax advice.',
  };
}

function writeDeliverables(res, outDir) {
  fs.mkdirSync(outDir, { recursive: true });
  const csvRows = [
    ['Scenario', 'Annual_Spend_USD', 'FIRE_4_0_Pct_USD', 'FIRE_3_5_Pct_USD', 'Progress_Pct', 'Years_To_FIRE_4Pct'],
    ...res.scenarios.map((s) => [
      s.label,
      s.annualSpend,
      s.fireNumber4Pct,
      s.fireNumber35Pct,
      s.progressPct4Pct,
      s.yearsToFire4Pct ?? '60+',
    ]),
  ];
  const csv = csvRows.map((r) => r.map(escapeCsv).join(',')).join('\n') + '\n';

  const md = [
    '# FIRE & Coast-FIRE Freedom Plan',
    '',
    `- **Verdict:** \`${res.verdict}\` · **Savings Rate:** ${res.savingsRatePct}% · **Real Return Assumption:** ${res.inputs.expectedRealReturnPct}%`,
    `- **Regular FIRE (4.0% / 3.5% SWR):** $${res.regularFire4Pct.toLocaleString('en-US')} / $${res.regularFire35Pct.toLocaleString('en-US')}`,
    `- **Coast-FIRE Number Today (to age ${res.inputs.targetAge}):** $${res.coastFireNumberToday.toLocaleString('en-US')} (${res.coastProgressPct}% funded)`,
    `- **Barista-FIRE Annual Income Gap:** $${res.baristaAnnualIncomeGap.toLocaleString('en-US')}/yr`,
    `- **Timeline:** ${res.yearsToFire !== null ? res.yearsToFire + ' yrs (age ' + res.freedomAge + ')' : '60+ yrs'} · **+5% Savings Rate Shaves:** ${res.yearsShavedWithPlus5PctSavings ?? 'N/A'} yrs`,
    `- **24-Month Cash Buffer:** ${res.cashBuffer.monthsCovered} months (\`${res.cashBuffer.status}\` · target $${res.cashBuffer.recommended24MoUsd.toLocaleString('en-US')})`,
    '',
    '## Scenarios',
    '| Tier | Annual Spend | 4.0% SWR (25x) | 3.5% SWR (28.6x) | Years |',
    '| :--- | ---: | ---: | ---: | ---: |',
    ...res.scenarios.map((s) => `| ${s.label} | $${s.annualSpend.toLocaleString('en-US')} | $${s.fireNumber4Pct.toLocaleString('en-US')} | $${s.fireNumber35Pct.toLocaleString('en-US')} | ${s.yearsToFire4Pct ?? '60+'} |`),
    '',
    '> ' + res.disclaimer,
    '',
  ].join('\n');

  fs.writeFileSync(path.join(outDir, 'fire-scenarios.csv'), csv, 'utf8');
  fs.writeFileSync(path.join(outDir, 'fire-plan.md'), md, 'utf8');
  fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(res, null, 2) + '\n', 'utf8');
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  if (!args.input) {
    console.error('Usage: node scripts/fire-freedom-engine.js --input <profile.json> [--out-dir ./fire-output]');
    process.exit(1);
  }
  const input = JSON.parse(fs.readFileSync(path.resolve(args.input), 'utf8'));
  const result = runFireFreedomPlan(input);
  if (args.outDir) writeDeliverables(result, path.resolve(args.outDir));
  console.log(JSON.stringify(result, null, 2));
}

const isDirect = process.argv[1] && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url));
if (isDirect) main();
