# V10.0.1 部署与维护

## 本地构建
```bash
python3 -m pip install -r requirements.txt
python3 corpus_evals/eval_runner.py
python3 scripts/build_v10_release.py --refresh
```

## Pages
GitHub Actions 在 `main` 更新时安装依赖、运行正向/负向回归与 Gate 3/4、校验 `docs/index.html` 与母版/演示数据同源、核验 SHA-256 清单，并直接发布 `docs/` 目录。

工作台入口：https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/  
旧路径 `/workbench/` 保留重定向。

## 目录纪律
活动目录只保留 V10；历史 V8 资产归档到 `archives/v8-legacy/` 或保留在 `assets/v8-release/`，不进入默认检索。更新规则时同步更新 Schema、脚本、测试夹具、Skill 和插件。

## 来源与公开安全
一手原件先在受控环境建账，记录 source_id / status / shareable。只有获准公开且完成脱敏的文件才能进入 GitHub。PARTIAL / BLOCKED 来源不得标记为已核验事实。
