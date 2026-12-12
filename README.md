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

This MVP turns local scored candidates into chosen and rejected pairs. It does not call a model or claim that scores are correct.

Run the tests:

```console
python test_pairs.py
```

Standard library only. The demo reads local fixtures and does not call a model or a network service.

What is missing is listed in [ROADMAP.md](ROADMAP.md).
