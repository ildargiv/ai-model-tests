# Test run report template

Save as: `results/<gpu-slug>/<model-slug>/<quant-slug>/<reasoning-slug>/<YYYY-MM-DD_HHMM>_<engine-or-runtime>/run.md`

## Meta
- Date/time:
- GPU/HW:
- Model:
- Quant/size:
- Reasoning level: (default / no-think / think-low / think-medium / think-high / reasoning budget)
- Engine/runtime:
- Context:
- Settings (temp, top_p, top_k, seed, max_tokens, reasoning_budget):
- Test suite: ai-model-tests (commit/version):
- Tester (GitHub):

## Results

| Test | Result | Score | Notes | Artifact |
|---|---|---:|---|---|
| SVG-001 | PASS/PARTIAL/FAIL | 0/8 |  | artifacts/svg-001/ |
| IF-001 | PASS/PARTIAL/FAIL | 0/8 |  | artifacts/if-001/ |
| GAME-001 | PASS/PARTIAL/FAIL | 0/10 |  | artifacts/game-001/ |

## Per-test details (optional but helpful)

### <TEST-ID>
- Prompt: as in test file / modified (if modified, why)
- Raw response: path
- Artifact: path
- Checklist:
  - [ ] ...
- Verdict: PASS / PARTIAL / FAIL
- Failure modes (if any): missed count / wrong geometry / invalid JSON / broken collisions / forbidden auto action / hallucinated tool / etc.
- Notes: what broke / what was surprising
