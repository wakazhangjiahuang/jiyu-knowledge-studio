# V10.0.1 部署与维护

## 本地构建
```bash
python3 -m pip install -r requirements.txt
python3 corpus_evals/eval_runner.py
python3 scripts/verify_skill_bundle.py
python3 scripts/test_mcp_server.py
python3 scripts/build_v10_release.py --refresh
```

## Pages
GitHub Actions 在 `main` 更新时安装依赖、运行正向/合成负向回归、验证 Skill 离线包与 GitHub 在线清单、测试 MCP 在线/离线传输、校验 `docs/index.html` 与母版/演示数据同源、核验 SHA-256 清单，并发布 `docs/` 目录。

工作台入口：https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/  
旧路径 `/workbench/` 保留重定向。

## 发布目录纪律
当前主分支和 Pages 只发布 V10.0.1 活动资产。自动化测试夹具必须是合成数据，只用于 CI；演示数据必须显著标记，不得作为事实源、客户案例或实测结果。不得保留旧版 Skill、工作台、MCP 兼容入口或历史项目样例。更新规则时同步更新 Schema、脚本、测试夹具、Skill 与插件包。

## 来源与公开安全
一手原件先在受控环境建账，记录 source_id / status / shareable。只有获准公开且完成脱敏的文件才能进入 GitHub。PARTIAL / BLOCKED 来源不得标记为已核验事实。
