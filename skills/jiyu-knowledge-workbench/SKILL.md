---
name: jiyu-knowledge-workbench
version: 10.0.1
description: 技域知识内容整理系统 V10：一手材料建账、L1/L2/L3 事实内核、单源双投影、六类动态 Canvas 图表、四门硬验。
---

# 技域知识内容整理工作台 V10

## 任务定位
将用户提供的对话、文件、音视频和网页材料提纯为唯一权威 `knowledge_ir.json`，再由同一事实内核生成：
- 投影 A：单文件、离线可运行的 V10 HTML 工作台；
- 投影 B：客户演示级口播十字段卡（01–10）。

**V10.0 工程落地指导书是系统基线。** 本版本包含第五个波浪点位 `S`（搜索长尾回访）；该扩展必须在数据、Schema、工作台和门禁中保持一致。

## 四条硬红线
1. 只输出符合 `schemas/jiyu_data.schema.json` 的 `data.json`，再用 V10 HTML 母版和编译器生成页面；不手写 HTML、不修改母版 JS。
2. 视频/网页链接必须先取得完整字幕或原文原件。无法取得时输出 `BLOCKED` 和缺失清单，禁止用摘要代替原件。
3. 04 原理页必须使用六类数据驱动 Canvas 图表；不得放视频时间戳、装饰图或手写简易 SVG 框图。
4. Gate 1–4 全部 PASS 且独立盲审完成后才可交付；任何失败都阻断交付，最多两轮定向修复。

## 八节点执行链
- n01 来源账本：A 对话 / B 文件 / C 网页链接；生成 `source_ledger.json`，记录 `source_id`、读取状态、公开许可。
- n02 深读清洗：去寒暄、广告和泛化 CTA；保留解释链、参数单位、前置条件、例外、失败边界。
- n03 知识建账：生成 `knowledge_ir.json`，按 L1/L2/L3 分层；L1 50%–70%，L2 20%–35%，L3 10%–20%；加权覆盖率普通内容 ≥85%、实操教程 ≥90%。
- n04 结构建模：生成 `jiyu_data.json`，完成 S01–S10 风格路由、封面、节点/子链、六类 Canvas 图表与十字段载荷。
- n05 投影 A：使用 `templates/jiyu_v10_workbench.html` 编译单文件离线 HTML。
- n06 投影 B：先定 08 完整正文，再倒推 04–07 钩子；01–10 字段强绑定 `unit_id`；图板与编辑表双向同步。
- n07 四门硬验和独立盲审。
- n08 更新 `docs/index.html`、`KB-MANIFEST.json` SHA-256 清单并发布 Pages。

## 十字段与漏斗/波浪
固定字段：f01 目标受众、f02 选题、f03 内容切入点、f04 封面主标题、f05 封面副标题、f06 黄金开场、f07 3–8 秒营销、f08 正文、f09 Calling、f10 评论。
- `f01`–`f10` 必须全部存在、非空且按顺序排列。
- 所有字段引用有效 `unit_id`；仅 f09 可使用 `CTA-01` 流程标识。
- `funnelTier=0..3` 对应 L1 公域曝光、L2 兴趣种草、L3 信任决策、L4 咨询承接。
- `wavePoint` 允许 A、B1、A2、B2、S；S 是搜索长尾回访点位，不代表流量预测。
- 08 正文默认完整展开，不能只保留摘要。

## 事实、推断与未知
- 事实：可定位到一手原件。
- 归纳：由多条原述组织得出，不新增事实。
- 推导：有明确前提；L3 至少绑定 2 条 L1/L2 并标记 `confidence=high|medium`。
- 未知：缺原件或独立证据，标记待核或 BLOCKED。
- 图表数字必须有可核验来源；示意数据必须在图表内显著标注“示意/非实测”。不得把 AI 生成图表、案例或数据冒充真实证据。

## 工程执行
在 Skill 根目录运行：
```bash
pip install -r requirements.txt
python3 scripts/read_kb.py kernel/00_v10_engineering_baseline.md --online
python3 scripts/qa_coverage.py path/to/knowledge_ir.json
python3 scripts/check_spoken_binding.py path/to/spoken_card.json path/to/knowledge_ir.json
python3 scripts/build_jiyu_v10_html.py templates/jiyu_v10_workbench.html path/to/data.json path/to/output.html
python3 corpus_evals/eval_runner.py
```
离线读取 Skill 内置资产时使用 `--offline`。`read_kb.py` 会校验 SHA-256；不得绕过公开清单或把自动化测试夹具当作事实来源。

## 四道门禁
1. Gate 1：覆盖率、L1/L2/L3 比例、L3 引用与置信度。
2. Gate 2：十字段完整性、字段顺序、引用可解析、漏斗/波浪点位。
3. Gate 3：最终 HTML 原始字节无凭据、密钥、私密路径。
4. Gate 4：Node 运行 5 页 × 10 风格 × 4 画幅（200 组合），检查 17 个 UI/风格 CSS 变量、六类 Canvas 实际绘制与交互处理器、04 无时间戳。

脚本 PASS 不等于事实正确。必须另做独立盲审，核对来源原件、数字单位、适用条件、失败边界、营销钩子兑现和图表数据来源。

## 测试与事实源隔离
`corpus_evals/fixtures/` 中的文件均为合成自动化测试夹具，只用于验证门禁行为，不得作为事实来源、客户案例或正向金标。正式任务只使用本轮用户提供且通过来源账本核验的材料，以及公开清单中标记为 active 的 V10.0.1 资产。未列入 Manifest 的文件不得被自动纳入知识检索。
