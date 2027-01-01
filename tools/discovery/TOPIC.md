# Topic-driven discovery pipeline

Finds, vets, converts, pre-screens and tunes skills for one topic, then proposes them in ONE pull request for review.
Nothing is auto-merged. Token policy: only `GITHUB_TOKEN` (or `GH_TOKEN`) from the environment.

```
python -m tools.discovery topic --topic tools/discovery/topics/storytelling.yaml --work topic-work
python -m tools.discovery topic --topic ... --stage prescreen          # stop after the QG pre-screen ranking
python -m tools.discovery topic --topic ... --qg-threshold 80          # override the pass threshold for this run
python -m tools.discovery topic --topic ... --open-pr --pr-branch discover/storytelling-skills
```

Python: `from topic_pipeline import run_pipeline; run_pipeline(topic, work, qg_threshold=80)`.

## Stages

1. **Search**: multi-query GitHub code search for `SKILL.md` files from the topic's `queries`, or a saved `candidates`
   list so a search can be replayed offline, plus `extra_sources` (for example prompt collections).
2. **Dedupe** against the catalog by id, source repo+path, content hash and content lines, plus name similarity and
   description similarity (token cosine).
3. **Licence** (routing, not rejection): the skill folder's own LICENSE wins, then a licence in the skill frontmatter,
   then the repository licence. Permissive licences (MIT, Apache-2.0, CC0-1.0, BSD-2-Clause, BSD-3-Clause, CC-BY-4.0)
   are imported with attribution. Any other or unknown licence goes to the **clean-room** path: a NEW original SkilLab
   skill (MIT, origin original, author spiderth0n / SkilLab) written from the capability only, with no reference to the
   source in the skill, its metadata, ATTRIBUTIONS or NOTICE. A similarity check (word 5-gram overlap and longest common
   substring) rejects a rewrite that is a near-copy of the source.
4. **MalSkill**: a malicious verdict stops the skill and opens its own issue assigned to spiderth0n.
5. **Convert** to `skills/<tier>/<category>/<id>` (`SKILL.md` + `skill.yaml`); hub lint must be clean and the repo
   validator must pass.
6. **QG pre-screen**: QG alone (ollama qwen2.5:1.5b, temperature 0, seeds 42/43/44); candidates ranked by score.
7. **Tune**: deterministic rewrites of the skill text (output contract, length budget, do-the-task rule, plain labels),
   guided by the SkilLab skills copy-editing, skill-creator and hallucination-guard. The rubric is written once and never
   changed. Tuning stops as soon as the skill reaches the threshold alone AND chained, and a skill is dropped after
   6 iterations without a new best score.
8. **PR**: passing skills, at most 50, on one branch and one pull request into `main`, with the score table in the body.

## Settings

| setting | where | default |
|---|---|---|
| `qg_threshold` | topic spec, or `--qg-threshold` | 100 |
| `category_max_tokens` | topic spec, e.g. `{creative-writing: 2048}` | 768 for every category |
| `chain_with` | topic spec: partner skill for chained QG | `pii-scrubber` |

`category_max_tokens` only changes the generation length limit for the named category. Raise it only when a skill
plateaus below the threshold because its outputs are cut off at 768 tokens. The rubric, judge, model, temperature and
seeds never change. The run writes `scores.md` (every tuned skill's alone and chained scores and its gap to 100) and
`topic-result.json` in the work folder.

## Scorecard and tuner (sentinel skills)

Stage 7 uses the two sentinel skills in `skills/sentinel/meta/`:

1. **skill-scorecard** scores each built candidate with QG alone and chained (seeds 42/43/44) and reports the min,
   mean and per-seed scores, pass or fail against the threshold (default 100), and the failure reasons
   (off-task, truncation or looping, missing Next options).
2. A candidate below the bar goes to **skill-tuner**, which works on a copy: content variants, then bounded
   "full example reply" blocks. A pass counts only when it passes again on a second verification run. It stops
   when a variant is verified, or after 6 iterations without a new best score. The rubric, judge, model and seeds
   never change.
3. The tuned copy is **re-scored** with the scorecard. It is imported only if the tuner verified it and the re-score
   passes. Otherwise it is **pending**: moved to `<work>/pending/<id>` (its rubric to `<work>/pending/rubrics/`),
   listed as `pending` in `scores.md`, and never put in the pull request.

Each tuned row carries `scorecard_before` and `scorecard_after`, and the report ends with `next_options`.

```
python -m tools.discovery scorecard <skill folder or id> --threshold 80 --chain-with narrative
python -m tools.discovery tune-skill <skill folder or id> --threshold 80 --out tuned/<id>
```

Python: `from scorecard import scorecard` and `from tuner import tune_skill` (tools/discovery on sys.path).
MCP (`python tools/mcp_server.py`): tools `skill_scorecard` and `skill_tuner`. This repo has no HTTP server for the
pipeline; the Router serves MCP tools over HTTP, so these two are reachable there once the Router lists them.
