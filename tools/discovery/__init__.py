"""Nightly skill discovery and full-library sweep for SkilLab-SKILLS.

Modules:
  github    minimal GitHub REST client (urllib, the per-run GITHUB_TOKEN only)
  catalog   the real current catalog: content hashes, source repos, ids
  discover  GitHub search for MIT repos with skill files, dedupe, candidate list (no LLM)
  checks    MalSkill wrapper, sanity checks, build into the SKILLS format
  issues    malicious-flag issues (one per skill + content hash) and the nightly report issue
  nightly   the orchestrator: discovery -> three-filter chain -> one PR; full-library sweep; report
"""
