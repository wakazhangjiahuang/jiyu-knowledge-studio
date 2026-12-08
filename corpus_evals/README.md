# V10 Regression Corpus

- `fixtures/qa_pass_fixture.json`：60/30/10 合成正向夹具，仅用于门禁测试。
- `fixtures/qa_ratio_invalid_fixture.json`：L2=16.67% 的合成负向夹具，验证 Gate 1 拒绝越界比例。
- `fixtures/spoken_pass_fixture.json`：十字段、有效 unit_id 与 S 点位测试夹具。
- `fixtures/spoken_invalid_fixture.json`：负向测试，故意包含不存在的 unit_id。
- `v10_sample_data.json`：仅用于验证 V10 HTML 结构、样式与交互；所有内容与图表均为合成演示占位，不是真实案例或实测结果。
- `demo_source_ledger.json`：演示素材的 BLOCKED 来源账本。

运行：`python3 corpus_evals/eval_runner.py`。回归通过表示正向夹具通过、合成负向夹具被正确拒绝、HTML 编译与运行门禁通过；不代表演示内容已完成事实核验。
