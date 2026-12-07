# sp01 · SS27 婴童纺织调色板

本案沿用仓库已收录的 `sp01`、`src-forecut-ss27` 和 `KU-REF-01` 至 `KU-REF-06`。原始 JSON 可比对，工作台中的浏览器修改属于工作副本。

| 本轮档案 | 路径 | 使用说明 |
| --- | --- | --- |
| Unified Knowledge IR | [ss27_ir_gold.json](../../corpus_evals/ss27_ir_gold.json) | 原有 6 条知识单元及推导依据 |
| 口播十字段 | [ss27_spoken_gold.json](../../corpus_evals/ss27_spoken_gold.json) | 原有十字段、漏斗阶段和波浪点位 |
| 编辑器和演示图板 | [sp01](https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/workbench/#spoken-sp01) | 可编辑、导出 Markdown 和交接 JSON |
| 本轮真实试跑 | [页面请求](workbench-request.json) · [Skill 回传](skill-result.json) · [核验记录](verification.json) · [编辑后 Markdown](sp01-edited.md) | 同一字段在工作台、回传包和恢复结果中一致 |

## 来源与待核事项

- 包中写明来源是《技域干货口播稿.txt》《口播稿十字段信息卡.png》和 Forecut SS27 分析资料。本轮附件是 V8 工程交付包及指导文件，缺上述一手原件。历史样例标签按原样存档，网页将其标记为「既有金标 · 原件待核」。
- IR 和口播正文使用「六个重点季节色」，口播切入点另写「八个重点颜色及分组」。原稿是否按不同口径计数待核，试跑不替原件下结论。
- 软件回归的 100% 是对 6 条已提供 IR 记录的加权覆盖。L1、L2、L3 比例约为 66.7%、16.7%、16.7%，L2 低于 V8 指导书 20%–35% 的目标。此结果用于既有样例兼容性复测。新内容可用 `qa_coverage.py --strict-ratios` 做严格比例核验。
- `f09` 继续保留 `CTA-01`，它是口播行动字段的流程标识。事实引用单元与这个标识分别处理。独立语义盲审与实录提词未在本轮软件验收中执行。
