# 技域知识内容整理系统 V10.0.1

**独立工作台：** https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/  
**V10 Skill 源码：** [skills/jiyu-knowledge-workbench/](skills/jiyu-knowledge-workbench/)（完整可安装 ZIP 随本轮交付）  
**V10 私有插件：** 本轮已创建独立 ChatGPT 插件，安装入口由交付说明提供。

## 系统定位
把多模态一手资料整理为唯一事实内核，再同源生成单文件离线 HTML 工作台与客户演示级口播十字段卡。

## 活动工程目录
- `kernel/`：V10 工程规则、来源处理、知识分层、口播十字段和门禁标准。
- `schemas/`：来源账本、Knowledge IR、十字段卡、HTML 载荷四份强契约。
- `templates/`：唯一活动母版 `jiyu_v10_workbench.html`。
- `scripts/`：V10 编译、四门校验、GitHub 清单读取和历史兼容脚本。
- `corpus_evals/`：正向/负向测试夹具、V10 演示数据与隔离的 legacy 样例。

## V10 主链
n01 来源账本 → n02 多模态深读 → n03 L1/L2/L3 唯一事实内核 → n04 结构与图表建模 → n05 离线 HTML → n06 十字段双投影 → n07 四门硬验与独立盲审 → n08 GitHub Pages 与 SHA-256 清单。

## 本次质量修订
V10.0.1 修复 L2 比例门禁、Gate 4 全矩阵运行测试、S 波浪点位 Schema 一致性、V8 活动文件残留与演示数据真实性标注。详见 `assets/v10-release/release-notes-v10.0.1.md`。

## 运行与验收
```bash
pip install -r requirements.txt
python3 corpus_evals/eval_runner.py
python3 scripts/build_v10_release.py --check
```

## 真实性边界
`corpus_evals/fixtures/` 是合成测试夹具；`corpus_evals/v10_sample_data.json` 是 UI 演示数据。当前发布包未附完整原始逐字稿和全部项目证据，因此演示内容不作为事实核验通过的真实案例。历史 `corpus_evals/legacy/` 与 `archives/sp01/` 仅供回溯，默认不进入 V10 执行链。

公开仓库只保存获准公开、完成脱敏的资产；客户私密原件、访问令牌、密钥不得进入仓库。
