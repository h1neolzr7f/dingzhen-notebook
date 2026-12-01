# Reproducible Core Benchmarks (`dingzhen-notebook`)

Run locally without OCR models or GUI dependencies:

```bash
python3 scripts/bench_core.py   # or: make bench
```

## Measured Baseline (`Python 3.13.16 · Linux x86_64`)

| Subsystem | Workload | Measured Result |
| --- | --- | --- |
| Pydantic Model + `integrity.assess_question` | 2,000 structured questions | **37,469 questions/s** |
| `packages.core.answers.parse_choice_answers` | 20,000 answer string parses | **771,797 ops/s** |
| `SQLiteRepository.upsert_question(assess=True)` | 500 persisted questions (SQLAlchemy 2.0 + SQLite) | **117.4 upserts/s** |
| `SQLiteRepository.review_queue` | 50 filtered review-queue fetches (500 rows) | **24.63 ms avg** |
