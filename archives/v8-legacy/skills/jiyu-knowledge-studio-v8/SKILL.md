---
name: jiyu-knowledge-studio-v8
description: 把文件、音视频、网页链接与对话等一手干货资料提纯为统一事实内核，同源交付技域 V8 离线演示工作台 HTML（含10套赛道全页换装、PC/平板/手机9:16/A4四画幅与动态链路播放）及客户演示级口播十字段图板（含销售漏斗层级定位、流量波浪点位与实时可编辑表）。适用于 AI 知识分享、Skill/Agent/工作流拆解、插画与母婴趋势资讯、书单拆书及 AI 产品推广素材制作；不修改任何参考 GitHub 仓库。
---

# jiyu-knowledge-studio-v8

将多模态一手干货原件提纯为唯一事实内核（Unified Knowledge IR），一次同源输出「技域 V8 精读演示 HTML」与「客户级口播十字段图板（漏斗定位 + 流量波浪 + 可编辑表）」。

## 何时使用

- 用户提供文件（PDF/DOCX/XLSX/图文/音视频）、网页链接或对话记录，要求整理成可阅读、可录屏演示的「技域 HTML」。
- 用户需要把同一份干货知识同步转化为可直接提词、带销售漏斗层级与账号波浪定位的「口播十字段信息卡」。
- 用户需要按赛道（AI 方法论、Skill/Agent 工作流、插画趋势、书单拆书、母婴材质、AI 产品推广等）输出多画幅（PC/平板/手机 9:16/A4 竖版）分享素材。

## GitHub 知识库联动与离线兜底

- 在线知识库索引：`https://raw.githubusercontent.com/wakazhangjiahuang/jiyu-knowledge-studio/main/KB-MANIFEST.json`
- 独立网页工作台：`https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/`
- 优先按需读取对应 `kernel/` 规则与 `schemas/` 契约；若宿主环境无外网，无缝回退使用本 Skill 内置的 `references/`、`schemas/`、`templates/` 与 `scripts/` 完整副本。严禁修改任何参考仓库。

## 执行主链（n01 -> n08）

1. **三模式入口与来源账本（n01）**：按 A(对话) / B(本地文件) / C(网页链接) 登记 `source_id`、读取状态（`FULL`/`PARTIAL`/`BLOCKED`）与 `shareable` 公开白名单。无可读原件时阻断并列缺失清单，禁止凭标题或封面脑补。
2. **多模态深读与反误删清洗（n02）**：逐字稿/字幕优先提取；清除博主自介、广告、引流 CTA 与口头禅；强保留解释句、前置条件、参数单位、例外与失败边界。
3. **三层知识建账与覆盖率硬门（n03）**：建立 `knowledge_ir.json`，划分 L1 原述（50%-70%）、L2 系统归纳（20%-35%）、L3 受约束推导（10%-20%，须绑定 >=2 条 L1/L2）；运行 `scripts/qa_coverage.py` 确保普通知识覆盖率 >=85%、实操教程 >=90%。
4. **结构建模与赛道路由（n04）**：按内容关系匹配语义表与矢量图，并匹配 10 套赛道视觉风格之一（S01-S10）。
5. **同源双投影编译（n05 & n06）**：
   - 投影 A：运行 `scripts/build_jiyu_v8_html.py` 将公开清洗字段编译进 `templates/jiyu_v8_workbench.html`，产出离线单文件 HTML（保留极简海报封面、四画幅切换、手机 9:16 原生竖排 SVG 与动态光点播放）。
   - 投影 B：同源填充 01-10 口播字段并绑定 `unit_id`，判定销售漏斗层级（`funnelTier` 0-3）与账号波浪点位（`wavePoint` A/B1/A2/B2），确保十字段编辑表与客户演示图板双向自动同步。
6. **写审分离双门禁（n07）**：
   - 第一关（脚本硬查）：依次运行 `scripts/qa_coverage.py`、`scripts/check_spoken_binding.py` 与 `scripts/check_public_bytes.py`。
   - 第二关（独立盲审）：对照原件核查 L1/L2/L3 边界、06/07 钩子在 08 正文 100% 兑现与口语顺口度。未通过按错因定向回退，最多 2 轮；超 2 轮显式降级交付。

## 常见红线与避坑

- 严禁把“看得明、理解到、学得会、做得到”等内部指导口号写入公开 HTML 页面正文。
- 严禁在 `check_public_bytes.py` 检出私密路径、凭据或未脱敏原件时放行交付。
- 严禁把 AI 构造示意数据伪装成真实业务回执；波浪图必须保留“运营示意·非流量预测”声明。

## 工作台交接与连接核对

- 查看本轮的公开档案时，先用 `python scripts/read_kb.py archives/asset-index.json --online` 通过清单校验资产。读取相应 `kernel/`、`schemas/` 或金标文件时使用同一命令。断网时用 `--offline` 校验包内副本，`kernel/` 自动映射到 `references/`。
- 用户提供工作台导出的 `sp01-workbench-request.json` 时，直接执行 `python scripts/workbench_handoff.py sp01-workbench-request.json --output skill-result.json`，交回 `skill-result.json` 供网页导入。保留原资产版本、十字段编号与引用。已编辑文案需要独立语义复审。
- 现刊地址 `/workbench/#spoken-sp01`。`sp01` 是既有金标，所引一手原件、六/八重点色口径与 L2 比例偏差见档案。在新资料流程的 n03 严格比例核验中加 `--strict-ratios`，按三层目标报告。
