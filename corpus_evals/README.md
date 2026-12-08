# V10 Regression Corpus

- `fixtures/qa_pass_fixture.json`：仅用于测试门禁的 60/30/10 合成占位数据，不是真实事实。
- `fixtures/spoken_pass_fixture.json`：十字段、有效 unit_id 与 S 点位测试夹具。
- `fixtures/spoken_invalid_fixture.json`：负向测试，故意包含不存在的 unit_id。
- `v10_sample_data.json`：仅用于验证 V10 HTML 结构、样式与交互；所有图表数字及来源说明均标记为演示/待核。
- `demo_source_ledger.json`：演示素材的 BLOCKED 来源账本。
- `legacy/`：历史 SS27 样例隔离区；原件缺失、L2 比例不达标，不能作为 V10 正向金标。

运行：`python3 corpus_evals/eval_runner.py`。回归通过的含义是正向夹具通过、负向/legacy 夹具被正确拒绝、HTML 编译与运行门禁通过；不代表演示样例的事实内容已完成独立核验。
