# Interpretability and evaluations

Public repository for W7-W8 mechanistic interpretability and LLM evaluation work.

Heavy dependencies are declared but deferred:

```bash
# W7
uv sync --group interp --group notebooks

# W8
uv sync --group evals
```

Current TransformerLens 3 differs materially from older ARENA notebooks. Follow the study-plan exercise API when reproduction requires it, and keep any legacy reference environment isolated.
