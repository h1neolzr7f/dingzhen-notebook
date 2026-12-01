#!/usr/bin/env python3
"""Reproducible local core benchmark for dingzhen-notebook (zero OCR/external APIs).

Measures:
  1. Pydantic Question model validation + official-field integrity transitions (2,000 items)
  2. Choice answer parser throughput (20,000 invocations)
  3. SQLiteRepository batch upsert + filtered review_queue query latency (500 questions)
"""
from __future__ import annotations

import json
import platform
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from packages.core.answers import parse_choice_answers
from packages.core.integrity import assess_question
from packages.core.models import (
    AttemptState,
    Evidence,
    Option,
    Paper,
    PipelineStatus,
    Question,
    QuestionType,
)
from packages.core.repository import SQLiteRepository


def make_question(paper_id: str, idx: int) -> Question:
    stem = f"第 {idx} 题：下列关于系统工程与算法复杂度的表述，正确的是（ ）。"
    opts = [
        Option(label="A", content_md="时间复杂度 O(n log n) 优于 O(n^2)"),
        Option(label="B", content_md="哈希表最坏查询必为 O(1)"),
        Option(label="C", content_md="SQLite 不支持事务回滚"),
        Option(label="D", content_md="以上均不正确"),
    ]
    complete = idx % 5 != 0
    return Question(
        id=Question.stable_id("fenbi", paper_id, idx, stem, opts),
        paper_id=paper_id,
        sequence=idx,
        question_type=QuestionType.SINGLE_CHOICE,
        stem_md=stem,
        options=opts,
        official_answer=["A"] if complete else None,
        user_answer=["B"],
        is_correct=False if complete else None,
        attempt_state=AttemptState.ANSWERED,
        official_explanation_md="归并排序平均与最坏均为 O(n log n)。" if complete else None,
        ocr_confidence=0.95 if complete else 0.62,
        parse_confidence=0.95 if complete else 0.62,
        evidence=Evidence(page_images=[f"page_{idx // 10}.png"]),
        verification_status=PipelineStatus.VERIFIED if complete else PipelineStatus.NEEDS_REVIEW,
    )


def main() -> None:
    # 1. Model creation + integrity assessment
    n_assess = 2000
    t0 = time.perf_counter()
    ready_cnt = 0
    review_cnt = 0
    for i in range(1, n_assess + 1):
        q = make_question("paper_bench_001", i)
        rep = assess_question(q)
        if rep.complete and q.verification_status != PipelineStatus.NEEDS_REVIEW:
            ready_cnt += 1
        else:
            review_cnt += 1
    assess_s = time.perf_counter() - t0

    # 2. Choice answer parser
    samples = ["A", "A, B, D", "答案：ACD", "B / C", "正确答案: D"]
    n_parse = 20000
    t0 = time.perf_counter()
    for i in range(n_parse):
        assert parse_choice_answers(samples[i % len(samples)]) is not None
    parse_s = time.perf_counter() - t0

    # 3. SQLiteRepository persistence + review_queue query
    n_db = 500
    with tempfile.TemporaryDirectory(prefix="dz-bench-") as tmp:
        repo = SQLiteRepository(Path(tmp) / "bench.db")
        repo.create_schema()
        repo.upsert_paper(Paper(id="paper_bench_001", title="2026 合成基准模拟卷"))

        qs = [make_question("paper_bench_001", i) for i in range(1, n_db + 1)]
        t0 = time.perf_counter()
        for q in qs:
            repo.upsert_question(q, assess=True)
        upsert_s = time.perf_counter() - t0

        t0 = time.perf_counter()
        for _ in range(50):
            rq = repo.review_queue("paper_bench_001")
        query_s = time.perf_counter() - t0

    print(json.dumps({
        "runtime": f"Python {platform.python_version()} ({platform.system()}/{platform.machine()})",
        "integrity_assess": {
            "questions": n_assess,
            "ready": ready_cnt,
            "forced_review": review_cnt,
            "questions_per_sec": round(n_assess / assess_s, 1),
        },
        "answer_parser": {
            "iterations": n_parse,
            "ops_per_sec": round(n_parse / parse_s, 1),
        },
        "sqlite_repository": {
            "upserted": n_db,
            "upsert_qps": round(n_db / upsert_s, 1),
            "review_queue_size": len(rq),
            "review_queue_avg_ms": round((query_s / 50) * 1000, 2),
        },
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
