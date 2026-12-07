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
