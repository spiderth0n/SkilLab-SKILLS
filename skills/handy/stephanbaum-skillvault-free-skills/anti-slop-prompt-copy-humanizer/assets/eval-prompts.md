# Eval Prompts — Humanize AI Copy

1. **Positive (Marketing):** "Make this landing page hero sound like a real founder wrote it — no buzzwords."
2. **Positive (Academic):** "Tighten this methods abstract in academic register without dropping citations or robust standard errors."
3. **Positive (German / EN-DE):** "Entferne typische KI-Floskeln aus diesem LinkedIn-Post, behalte aber englische Fachbegriffe und du-Ton."
4. **Negative (Do Not Trigger):** "Translate this legal NDA from English to Spanish verbatim."
5. **Multi-Intent (Primary):** "Clean up the AI tone in this cold email and give me the rewrite only, keeping $4,800 and 14 days exact."

**Riskiest Edge Case:** Over-casualizing formal academic or legal prose (turning `significant at p < 0.05` into conversational filler or deleting hedging required by empirical evidence). Always lock register and verified numbers first.
