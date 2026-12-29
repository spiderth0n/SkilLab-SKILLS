# Hallucination & Source Verification Rubric

## High-Risk Failure Codes

| Code | Severity | Penalty | Trigger Rule |
| :--- | :--- | :---: | :--- |
| `CONTRADICTED_NUMBER` | CRITICAL | -32 | Relative drift `> 10%` or unit mismatch (`%` vs `x` vs `$B`) |
| `BROKEN_OR_PLACEHOLDER_LINK` | CRITICAL | -32 | HTTP `>= 400`, failed fetch, `example.com`, `tbd`, or `localhost` |
| `MISQUOTED_SOURCE` | CRITICAL | -32 | Quoted wording does not match retrieved excerpt verbatim |
| `STALE_DATA` | MEDIUM | -12 | Source year is `>= 3` years older than `--ref-year` (unless `evergreen: true`) |
| `MISSING_SOURCE_URL` | MEDIUM | -12 | Stat or named-source claim lacks a citation link |
| `UNLINKED_SUPERLATIVE` | MEDIUM | -12 | Words like *fastest*, *largest*, *#1*, *only*, *guaranteed* without proof |
| `MINOR_ROUNDING_DRIFT` | LOW | -4 | Relative drift between `2%` and `10%` |

## Verdict Thresholds

- **`SAFE_TO_PUBLISH`:** Trust Score `>= 85`, zero CRITICAL flags, zero stale/unverified flags.
- **`REVISE_BEFORE_SENDING`:** Trust Score `55–84`, or stale/unverified claims present.
- **`DO_NOT_PUBLISH`:** Trust Score `< 55`, or **any** CRITICAL flag (`CONTRADICTED_NUMBER`, `BROKEN_OR_PLACEHOLDER_LINK`, `MISQUOTED_SOURCE`).

## Common AI Draft Traps to Check First

1. **Phantom Analyst Attribution:** AI attributes invented numbers to *Gartner*, *McKinsey*, or *Forrester* with no direct report title or link.
2. **Zombie Benchmarks:** Re-using 2021–2022 market-size stats inside a 2026 pitch deck without labeling them historical.
3. **Confident Rounding Errors:** Turning *"up to 18%"* into *"nearly 30%"* or swapping *revenue* with *bookings*.
4. **Placeholder URLs:** Shipping draft links containing `example.com`, dead redirect slugs, or hallucinated blog paths.
