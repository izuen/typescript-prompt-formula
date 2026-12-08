# One-Shot TypeScript Prompt Formula

[![make.fun competition](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![make.fun rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/izuen/typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![make.fun reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/izuen/typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A make.fun entry for the **One-Shot TypeScript Prompt Formula** bounty.

- `main.py` — the entrypoint (standard library only): writes the entry
  to `/output/entry.txt`.

The entry:

> You are a senior TypeScript engineer building [APP] with [STACK] for [USER]. Rules, no exceptions: strict mode on; no any, no escape-hatch assertions, no ts-ignore/ts-expect-error, no non-null assertions — fix the type or narrow it. Every function has explicit input and output types; every error path is typed and handled — never swallow errors, never log-and-continue, no unhandled rejections; no dead code, no TODOs, no stubs. Tests first: unit tests for every public function plus its edge cases, then implement until all pass. Gate before you call it done: npm run typecheck, npm run lint, npm run test, npm run build — all green, zero warnings. Verify by running the app end-to-end through [MAIN FLOW]; fix every failure yourself and re-run the gate. Proof of shipped: paste the four green command outputs, the test count, and a 3-line demo transcript. If anything is ambiguous, pick the safest typed option and say so.

## License

MIT. See [LICENSE](LICENSE).
