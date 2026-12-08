# 04｜写审分离双门禁与定向打回规范

## 第一关：确定性脚本硬查
1. `python3 scripts/qa_coverage.py knowledge_ir.json`（覆盖率与 L1/L2/L3 比例）
2. `python3 scripts/check_spoken_binding.py spoken_10fields.json knowledge_ir.json`（十字段完整性、unit_id 闭合、漏斗与波浪参数）
3. `python3 scripts/check_public_bytes.py output.html`（零私密路径、零凭据、零内部元口号）

## 第二关：独立盲审复核
使用最小上下文对照原始来源核查：L1/L2/L3 是否越界、06/07 开场承诺是否在 08 正文 100% 兑现、正文是否顺口无 AI 套话。

## 定向打回与显式降级
未通过按错因定向回退对应节点（缺事实回 n02、缺覆盖回 n03、口播脱节回 n06），最多 2 轮；超 2 轮交付最佳版本并显式列出缺口（区分 PASS / FAIL / BLOCKED / NOT_RUN）。
