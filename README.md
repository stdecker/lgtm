# claude-skills

Personal [Claude](https://claude.ai) skills.

## lgtm — "Looks Good To Me" protocol

A default working style for Claude: do what was asked without scope creep or unilateral changes, keep unmentioned parameters/sections/positions unchanged, keep replies short, flag real bugs briefly (without fixing them unasked), and treat "good enough" as done.

- [`lgtm/SKILL.md`](lgtm/SKILL.md) — the full skill.
- [`lgtm/always-on.md`](lgtm/always-on.md) — compact version for always-on use.
- [`lgtm/evals/`](lgtm/evals) — test cases (runnable with `claude plugin eval`).

### Install

**Claude Code** — copy the skill and make it always on:

```bash
cp -r lgtm ~/.claude/skills/lgtm
cat lgtm/always-on.md >> ~/.claude/CLAUDE.md
```

**claude.ai / Cowork** — paste the contents of `lgtm/always-on.md` into Settings → Profile → preferences, and/or upload the skill folder under Settings → Capabilities → Skills.

### Test results (iteration 1)

| | With skill | Without |
|---|---|---|
| Assertion pass rate (4 cases) | 100% | 69% |
