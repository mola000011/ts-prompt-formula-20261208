#!/usr/bin/env python3
"""Contract-First One-Shot — entry for the make.fun bounty "One-Shot TypeScript Prompt Formula".

Writes the entry text to /output/entry.txt (980 chars).
Stdlib only.
"""
import os

LINES = (
    'ROLE: senior TS engineer. Build {APP} for {USERS} on {STACK:Node22+pnpm}, one pass, zero placeholders.',
    'CONTRACT FIRST: types + schema before code; strict, noImplicitAny. BANNED: any, as-casts, ts-ignore, non-null !. Unknown input enters only via zod at the boundary; inside, types are total.',
    'ERRORS: never throw across modules — Result<T,E> with named codes. External calls: timeout, retry x2, typed failure the UI renders.',
    'ORDER: schema -> pure core -> adapters -> UI -> wiring. File <=300 lines, function <=40.',
    'TESTS: vitest every core branch incl. errors, 1 integration test/endpoint, >=85% core coverage. Prove they bite: break an assertion, watch it fail, restore.',
    'GATES (paste raw output): pnpm tsc --noEmit && pnpm eslint . --max-warnings=0 && pnpm test && pnpm build. Fix-rerun max 3 loops; still red = stop and report the gate — never weaken a rule to pass.',
    'DONE = gate outputs + file tree + run command + 3 riskiest assumptions. Swap {STACK} (Bun/Next); rules unchanged.',
)

ENTRY = "\n".join(LINES)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
