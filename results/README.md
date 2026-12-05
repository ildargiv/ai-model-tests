# Community results

You can publish your test results here — even if you do not have one of the GPU flight-log cards.

- Have a **Tesla V100 / RTX 3060 / CMP 90HX** flight-log card? You can also publish in the matching GPU journal (see main [README](../README.md)).
- Have **any other GPU/CPU/Mac**? Publish here.

All prompts and scoring checklists come from this repo: [tests/](../tests/).

## Hierarchy (by GPU, model, quant, reasoning level)

```text
results/
  README.md
  TEMPLATE.md
  <gpu-slug>/
    <model-slug>/
      <quant-slug>/
        <reasoning-slug>/
          <YYYY-MM-DD_HHMM>_<engine-or-runtime>/
            run.md
            artifacts/
              <test-id-lowercase>/...
```

### Naming examples

- GPU: `rtx-4090-24gb`, `rtx-3060-12gb`, `tesla-v100-32gb`, `rx-7900-xtx-24gb`, `m2-max-64gb`, `cpu-i7-12700`
- Model: `qwen4-35b-a3b`, `qwen3.8-flash-next`, `qwen3.5-27b`, `llama-3.1-8b`, `deepseek-v3.2`
- Quant: `iq3_xxs`, `q4_k_m`, `q5_k_m`, `q8_0`, `fp16`, `bf16`
- Reasoning: `default` (if model has no thinking mode), `no-think`, `think-low`, `think-medium`, `think-high`, `reasoning-on`

Example:

```text
results/
  rtx-4090-24gb/
    qwen4-35b-a3b/
      q4_k_m/
        think-high/
          2026-12-06_1200_llama-cpp-b1234/
            run.md
            artifacts/
              svg-001/output.svg
              game-001/game.html
```

## How to submit

1. Run tests from [../tests/](../tests/) (start with 3-5: `IF-001`, `REASON-001`, `SVG-001`, `GAME-001`, `CODE-002`).
2. Save artifacts and fill `run.md` (use [TEMPLATE.md](TEMPLATE.md) as a base).
3. Open a Pull Request adding your run folder. Or open an Issue with `run.md` + artifacts.

Failed/partial results are welcome.

## Popular models to test (suggestions)

Small (fast smoke):
- `llama-3.2-3b` (Q4_K_M / Q8_0)
- `qwen2.5-7b-instruct` (Q4_K_M)
- `gemma-2-9b-it` (Q4_K_M)

Mid:
- `qwen3.5-27b` (Q4_K_M / IQ3_XXS)
- `gemma-3-27b` (Q4_K_M)
- `mistral-small-24b` (Q4_K_M)

Large / MoE:
- `qwen3.8-flash-next` (IQ3_XXS / UD-Q4_K_XL)
- `qwen4-35b-a3b` (FP8 / Q4_K_M) — newest Qwen4 MoE (Dec 2026); also test `no-think` vs `think` reasoning levels
- `deepseek-v4.1-flash` (IQ2_XXS)
- `llama-3.1-70b` (Q4_K_M / IQ2)

Pick any model/quant you actually use — this list is only a starting point.
