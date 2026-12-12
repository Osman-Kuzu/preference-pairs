# preference-pairs

Preference data is easier to inspect when scored candidate answers become explicit chosen and rejected pairs.

```console
python pairs.py preferences.jsonl pairs.jsonl
```

```text
pairs: 2
chosen: capital of France -> Paris
chosen: 2+2 -> 4
```

## How it works

Each JSONL row contains a prompt, two candidate answers, and a score for each answer. The higher-scored answer becomes `chosen`; the other becomes `rejected`. Tied rows are skipped, and the remaining pairs are written to the output JSONL file. The scores come from your input data, so this command organizes them rather than judging their quality.

Run the tests:

```console
python test_pairs.py
```

Standard library only. The demo reads local fixtures and does not call a model or a network service.

Further work is tracked in [ROADMAP.md](ROADMAP.md).
