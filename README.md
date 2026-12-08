# 技域知识内容整理系统 V10.0.1

**独立工作台：** https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/  
**V10 Skill 源码：** [skills/jiyu-knowledge-workbench/](skills/jiyu-knowledge-workbench/)  
**工程基线：** V10.0 工程指导书；当前活动修订：V10.0.1。

## 系统定位
把多模态一手资料整理为唯一事实内核，再同源生成单文件离线 HTML 工作台与客户演示级口播十字段卡。

## 唯一活动工程目录
- `kernel/`：工程规则、来源处理、知识分层、口播十字段和门禁标准。
- `schemas/`：来源账本、Knowledge IR、十字段卡、HTML 载荷四份强契约。
- `templates/`：唯一活动母版 `jiyu_v10_workbench.html`。
- `scripts/`：V10 编译、四门校验、知识清单读取、Skill 包与 MCP 连通测试。
- `corpus_evals/`：合成正向/负向测试夹具与明确标记的 UI 演示数据。

## V10 主链
n01 来源账本 → n02 多模态深读 → n03 L1/L2/L3 唯一事实内核 → n04 结构与图表建模 → n05 离线 HTML → n06 十字段双投影 → n07 四门硬验与独立盲审 → n08 GitHub Pages 与 SHA-256 清单。

## V10.0.1 质量收敛
- 严格执行 L1/L2/L3 比例与 L3 来源、置信度约束。
- Gate 4 覆盖 200 个页面/风格/画幅组合与六类 Canvas。
- 以纯合成负向夹具验证 L2=16.67% 必须被 Gate 1 拒绝。
- 当前发布树只保留 V10.0.1 活动资产与测试工具；不包含旧版 Skill、工作台、兼容入口或历史项目样例。
- 演示卡片统一标记为合成演示，不得当作真实项目案例、实际运行或性能证据。

## 运行与验收
```bash
pip install -r requirements.txt
python3 corpus_evals/eval_runner.py
python3 scripts/verify_skill_bundle.py
python3 scripts/test_mcp_server.py
python3 scripts/build_v10_release.py --check
```

## 真实性边界
`corpus_evals/fixtures/` 全部是合成测试数据；`corpus_evals/v10_sample_data.json` 仅用于验证 UI 结构、样式与交互。它不代表真实项目、实际部署、性能测试或商业案例。真实任务必须从用户提供的一手原件开始建账；缺失原件、官方参数或运行回执时明确标记待核或 BLOCKED。

公开仓库只保存获准公开、完成脱敏的资产；客户私密原件、访问令牌、密钥不得进入仓库。
