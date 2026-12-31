# Exporting skills to other agents

Every skill folder is a standard SKILL.md skill, so [SkilLab-hub](https://github.com/spiderth0n/SkilLab-hub) converts it
to other agents' formats. Install it with `pip install "git+https://github.com/spiderth0n/SkilLab-hub@SkilLab-hub-V2"`.

~~~bash
S=skills/handy/finance/invoice-drafting
skillab-hub lint $S --strict                 # the same lint CI runs
skillab-hub convert $S --to claude  --out out   # Claude / Anthropic skill (lossless)
skillab-hub convert $S --to cursor  --out out   # .cursor/rules/invoice-drafting.mdc
skillab-hub convert $S --to codex   --out out   # AGENTS.md section (Codex)
skillab-hub convert $S --to gemini  --out out   # GEMINI.md (Gemini CLI)
skillab-hub convert $S --to openai  --out out   # invoice-drafting.openai.json (custom GPT / Assistants instructions)
skillab-hub convert $S --to mcp     --out out   # invoice-drafting-mcp/ prompt server
~~~

Notes per target:

- **Claude**: copy the folder into `~/.claude/skills/` or a project's `.claude/skills/`. No conversion needed.
- **Cursor**: rules can't bundle files. SkilLab-hub copies extra files (references/, scripts/) to `.skillab/resources/<id>/`
  and points the rule there.
- **Codex and Gemini**: AGENTS.md and GEMINI.md are always-on, so convert only the few skills a project needs, or
  the file gets long. Description-based selection is lost.
- **GPTs**: paste the generated instructions into a custom GPT; the description becomes the GPT description.
  Scripts don't run there.
- **MCP**: the generated prompt server exposes the skill as an MCP prompt. To serve the whole catalog with search and
  routing instead, use `python tools/mcp_server.py` from this repo.

The JSON Schemas in skill.yaml (`input_schema`, `output_schema`) map directly to function or tool parameters
when you wrap a skill as a tool.
