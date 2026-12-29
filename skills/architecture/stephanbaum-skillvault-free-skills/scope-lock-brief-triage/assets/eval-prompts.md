# Eval Prompts — Scope Lock: Brief & Prompt Triage

1. **Positive (Incident + Chaos):** "Our webhook drops events, CI is red, auth feels slow, and also write a launch tweet — fix everything asap."
2. **Positive (Thread Compression):** "Summarize this messy 40-line meeting dump into decisions, open questions, and the single next action."
3. **Positive (German):** "Sortiere diese überladene Feature-Idee in einen klaren Scope-Vertrag mit genau einer Rückfrage."
4. **Negative (Do Not Trigger):** "Build a full 4-level McKinsey MECE issue tree with 80/20 CSV prioritization."
5. **Multi-Intent (Primary):** "Help me figure out what to actually send the dev team from this rambling client email."

**Riskiest Edge Case:** Over-triaging a simple 1-line question (like *"How do I sort an array in JS?"*) into a 15-line contract. Always answer tiny clear prompts directly with zero ceremony.
