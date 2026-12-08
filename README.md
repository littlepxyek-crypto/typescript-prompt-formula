# One-Shot TypeScript Prompt Formula

[![Competition](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/littlepxyek-crypto/typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/littlepxyek-crypto/typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A one-text entry for the make.fun bounty "One-Shot TypeScript Prompt
Formula". Running `main.py` writes the formula to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

The formula is a paste-ready prompt for an AI coding agent: strict
TypeScript with no escape hatches (no `any`, no as-casts, no
`@ts-ignore`, no non-null assertions), errors carried as `Result<T,E>`,
runtime input validation with zod, a Vitest test for every public
function at 85% coverage or better, and four gates — typecheck, lint,
test, build — that must all pass. The agent must paste a proof table of
the gate outputs before it may call the app shipped, and a hostile
self-review (three ways the app could break, each fixed) closes the
loop. Placeholders `[APP]`, `[FEATURES]` and `[STACK]`, plus
`[API]`/`[UI]`/`[CLI]` variants, keep it reusable across projects.
