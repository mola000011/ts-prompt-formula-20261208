# Contract-First One-Shot

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/mola000011/ts-prompt-formula-20261208/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/mola000011/ts-prompt-formula-20261208/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A contract-first prompt formula for one-shot TypeScript builds: banned escape hatches, Result errors, tests that prove they bite, and raw gate output before DONE. Written for the make.fun bounty "One-Shot TypeScript Prompt Formula":
https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351

## Entry

> ROLE: senior TS engineer. Build {APP} for {USERS} on {STACK:Node22+pnpm}, one pass, zero placeholders.
> CONTRACT FIRST: types + schema before code; strict, noImplicitAny. BANNED: any, as-casts, ts-ignore, non-null !. Unknown input enters only via zod at the boundary; inside, types are total.
> ERRORS: never throw across modules — Result<T,E> with named codes. External calls: timeout, retry x2, typed failure the UI renders.
> ORDER: schema -> pure core -> adapters -> UI -> wiring. File <=300 lines, function <=40.
> TESTS: vitest every core branch incl. errors, 1 integration test/endpoint, >=85% core coverage. Prove they bite: break an assertion, watch it fail, restore.
> GATES (paste raw output): pnpm tsc --noEmit && pnpm eslint . --max-warnings=0 && pnpm test && pnpm build. Fix-rerun max 3 loops; still red = stop and report the gate — never weaken a rule to pass.
> DONE = gate outputs + file tree + run command + 3 riskiest assumptions. Swap {STACK} (Bun/Next); rules unchanged.

## Run

```sh
python3 main.py
```

Writes the entry (980 chars) to `/output/entry.txt`.
Python 3, standard library only.
