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

## 本版入口与维护

- [V8 工作台](https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/workbench/) · [检索知识档案](https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/workbench/library.html) · [工程指导书](https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/assets/v8-release/engineering-guide-v8.html)
- [本轮资料原件](https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/workbench/library.html#id=JIYU-V8-RELEASE) · [sp01 档案与试跑](https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/workbench/library.html#id=sp01) · [十字段编辑](https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/workbench/#spoken-sp01)
- [知识库清单](KB-MANIFEST.json) · [MCP 接入说明](mcp/README.md) · [已接好知识库的 V8 Skill ZIP](https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/assets/v8-release/jiyu-v8-skill-connected.zip)。V8 安装名称为 `jiyu-knowledge-studio-v8`，区分原包同名的工作台生成技能，上传原包保存在工程档案中。

修改原始规则、模板、公开档案或数据后，从本仓库根目录执行 `python3 scripts/build_v8_site.py --refresh`，重建 `docs/index.html`、Skill 的离线副本和公开清单。`node scripts/build-registry.mjs` 复核提交内容并生成 `_site`。其中 `knowledge.json` 管理档案层级，`archives/asset-index.json` 管理 MCP 档案路径，两者修改时沿用既有资产 ID。已有真实源文件记录在相应档案，尚未取得的一手原件和语义复审保留待核。

浏览器十字段编辑以当前电脑上的草稿保存，Markdown 与交接 JSON 使用同一编辑状态。工作台侧负责演示、编辑与交接，多模态原件阅读及事实整理由 V8 Skill 执行。MCP 为可离线的本地 stdio 服务，可按需读 GitHub 公开清单。
