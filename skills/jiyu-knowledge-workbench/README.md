# 技域知识内容整理工作台 V10 Skill

- Skill ID：`jiyu-knowledge-workbench`
- Package version：`10.0.1`
- 工程基线：V10.0（2026-12-07）；同步纳入 V10 Skill 中的 S 搜索长尾回访扩展。
- 依赖：Python 3.10+、`jsonschema>=4.23,<5`、Node.js 18+。

## 导入
将本 ZIP 导入 ChatGPT Skill / Codex Skill 环境。保持 `kernel/`、`schemas/`、`templates/`、`scripts/`、`corpus_evals/` 的相对路径，不要拆散目录。

## 首次自检
```bash
pip install -r requirements.txt
python3 corpus_evals/eval_runner.py
```
通过后，再用 `START_PROMPT.txt` 启动具体任务。

## 说明
`corpus_evals/fixtures/` 全部为合成自动化测试夹具，不是真实案例或事实来源。演示 HTML 的示例内容与图表数值均标记为演示占位，不得作为实测证据。
