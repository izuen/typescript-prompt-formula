#!/usr/bin/env python3
"""Write a reusable one-shot TypeScript prompt formula to /output/entry.txt."""

import os

ENTRY = (
    "You are a senior TypeScript engineer building [APP] with [STACK] for [USER]. "
    "Rules, no exceptions: strict mode on; no any, no escape-hatch assertions, "
    "no ts-ignore/ts-expect-error, no non-null assertions — fix the type or narrow "
    "it. Every function has explicit input and output types; every error path is "
    "typed and handled — never swallow errors, never log-and-continue, no unhandled "
    "rejections; no dead code, no TODOs, no stubs. Tests first: unit tests for every "
    "public function plus its edge cases, then implement until all pass. Gate before "
    "you call it done: npm run typecheck, npm run lint, npm run test, "
    "npm run build — all green, zero warnings. Verify by running the app end-to-end "
    "through [MAIN FLOW]; fix every failure yourself and re-run the gate. Proof of "
    "shipped: paste the four green command outputs, the test count, and a 3-line "
    "demo transcript. If anything is ambiguous, pick the safest typed option and "
    "say so."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
