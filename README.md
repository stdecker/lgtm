# lgtm — "Looks Good To Me" protocol for Claude

A default working style for [Claude](https://claude.ai): do what was asked without scope creep or unilateral changes, keep unmentioned parameters/sections/positions unchanged, keep replies short, flag real bugs briefly (without fixing them unasked), and treat "good enough" as done.

- [`SKILL.md`](SKILL.md) — the full skill.
- [`always-on.md`](always-on.md) — compact version for always-on use.
- [`evals/`](evals) — test cases (runnable with `claude plugin eval`).

## Install

**Claude Code** — install the skill and make it always on:

```bash
git clone https://github.com/stdecker/lgtm ~/.claude/skills/lgtm
cat ~/.claude/skills/lgtm/always-on.md >> ~/.claude/CLAUDE.md
```

**claude.ai / Cowork** — paste the contents of `always-on.md` into Settings → Profile → preferences, and/or upload this folder as a skill under Settings → Capabilities → Skills.

## Test results (iteration 1)

| | With skill | Without |
|---|---|---|
| Assertion pass rate (4 cases) | 100% | 69% |
