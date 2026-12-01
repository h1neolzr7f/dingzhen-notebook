# System Architecture (`dingzhen-notebook`)

```mermaid
flowchart LR
    subgraph Intake["采集层（本地优先）"]
        AND["Android Capture App / ADB"] --> IMG["image_processing (去噪/分页/裁切)"]
        FILE["本地截图目录导入"] --> IMG
    end

    subgraph Parse["识别与完整性门禁"]
        IMG --> OCR["packages/ocr (PaddleOCR / 可插拔引擎)"]
        OCR --> PARSER["packages/parser (题干/选项/官方答案抽取)"]
        PARSER --> GATE["packages/core/integrity.py (置信度与官方字段门禁)"]
    end

    subgraph Storage["持久化与工作流"]
        GATE -->|完整且高置信| READY["READY（已入库）"]
        GATE -->|缺答案/低置信/缺证据| REVIEW["NEEDS_REVIEW（强制人工校对）"]
        READY --> DB["SQLiteRepository (SQLAlchemy 2.0)"]
        REVIEW --> DB
    end

    subgraph Output["复习与导出"]
        DB --> UI["PySide6 Desktop UI & AI 辅助解析（绝不覆写官方字段）"]
        DB --> BUILD["paper_builder + exporters (Unicode PDF / HTML / 错题包)"]
    end
```

## 核心工程不变式（Design Invariants）

1. **官方字段不可覆写**：AI 解析与辅助标签永远写入独立字段，绝不覆盖官方答案与官方解析。
2. **缺证据强制降级**：`Question.force_incomplete_to_review` 与 `integrity.assess_question` 保证缺少官方答案、解析、图片证据或低于置信度阈值的题目自动落入 `NEEDS_REVIEW` 队列，防止脏数据污染错题库。
3. **离线可复现测试与基准**：核心数据层与状态机脱离 OCR / GUI 独立可测，基准测试见 [BENCHMARKS.md](BENCHMARKS.md)。
