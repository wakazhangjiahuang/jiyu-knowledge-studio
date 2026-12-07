# 技域知识内容整理系统（jiyu-knowledge-studio · V8.0）

把多模态一手干货原件（文件、音视频、网页链接、对话）经唯一事实内核（Unified Knowledge IR）双投影编译为：
1. **技域 V8 离线演示工作台 HTML**（10 套日常高频赛道全页同步换装 + PC / 平板 / 手机 9:16 竖排 / A4 竖版四画幅 + 动态明暗与信号光点播放）。
2. **客户级口播十字段演示图板**（四层销售漏斗定位 + 账号流量波浪点位图 + 01–10 可编辑表双向实时同步）。

## 独立网页工作台
- 启用 GitHub Pages 后访问：`https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/`（对应仓库内 `docs/index.html`）

## 五目录资产结构
- `kernel/`：三模式入口与反误删清洗、L1/L2/L3 与覆盖率硬门、十字段与漏斗波浪规范、写审分离双门禁。
- `schemas/`：`source_ledger`、`knowledge_ir`、`spoken_10fields` 三份 JSON Schema。
- `templates/`：定稿 `jiyu_v8_workbench.html` 标准母版。
- `scripts/`：4 个确定性门禁与编译脚本（`qa_coverage.py` / `check_spoken_binding.py` / `check_public_bytes.py` / `build_jiyu_v8_html.py`）。
- `corpus_evals/`：真实金标样例（`SS27 婴童纺织调色板`）与一键回归自测 `eval_runner.py`。

## 一键回归自测
```bash
python3 corpus_evals/eval_runner.py
```

## 隔离红线
本仓库为完全独立新建知识库，严禁修改 `zhiyan-marketing-workbench` 等任何历史参考仓库。
