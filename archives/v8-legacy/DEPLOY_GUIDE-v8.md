# GitHub 一键部署与 Pages 发布指南

1. 在您的 GitHub 账号（`https://github.com/wakazhangjiahuang`）新建公开仓库：`jiyu-knowledge-studio`（不要勾选 Initialize README，保持空仓）。
2. 解压 `jiyu-knowledge-studio-github-v8.zip`，进入解压目录执行：
```bash
git init
git branch -M main
git add .
git commit -m "feat: initialize jiyu-knowledge-studio V8.0 workbench & KB"
git remote add origin https://github.com/wakazhangjiahuang/jiyu-knowledge-studio.git
git push -u origin main
```
3. 在仓库 `Settings -> Pages -> Build and deployment -> Source` 选择 **GitHub Actions**。
4. 等待约 1 分钟，`Deploy Jiyu Knowledge Workbench to GitHub Pages` 运行绿勾后，即可打开独立工作台：
   `https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/`
5. 核验 GPT Skill 与 Gemini Skill 连接的知识库索引链接可直读：
   `https://raw.githubusercontent.com/wakazhangjiahuang/jiyu-knowledge-studio/main/KB-MANIFEST.json`

## 已有仓库的增量维护

项目的 Pages 来源已设为 GitHub Actions。提交至 `main` 后，自动校验并由 `.github/workflows/deploy-pages.yml` 发布。修改规则、档案、模板或源数据时，先执行 `python3 scripts/build_v8_site.py --refresh`，再执行 `node scripts/build-registry.mjs`。保留 `sp01`、`KU-REF-*` 等历史标识，五份原始交付文件见知识档案。

MCP 的本机接入见 [mcp/README.md](mcp/README.md)。V8 Skill 的已连接版和处理 `sp01` 的真实往返分别从维护说明及样例档案进入。
