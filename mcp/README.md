# 技域 V8 本地 MCP

入口为 `python3 mcp/server.py`，使用 stdio。GitHub Pages 提供网页和静态资产。支持 stdio 的客户端负责启动本地 MCP 进程。

| 工具 | 输入 | 响应 |
| --- | --- | --- |
| `search_assets` | `query` | 以档案 ID、标题或来源 ID 查找公开档案 |
| `get_asset` | `asset_id` | 返回档案直达链接；`sp01` 附原始 IR 和十字段 JSON |
| `validate_spoken_handoff` | `payload` | 按项目版本、字段 ID 和证据引用检查交接，返回可重导的草稿 |

从克隆后的仓库配置客户端。以下以 Codex CLI 为例，路径用本地仓库绝对路径。

```sh
codex mcp add jiyu-knowledge-studio -- python3 /absolute/path/jiyu-knowledge-studio/mcp/server.py
```

加 `--online` 时，查询按 GitHub Raw 发布清单的 SHA-256 核对公开 JSON。本地方式可离线检索已克隆版本。交接按克隆版本的 `sp01` 原稿校验，若同步版本变化，先更新仓库再接收新版交接。修改后的文本通过结构校验后仍标记待语义复审。

可用普通客户端调用 `get_asset`，传 `{"asset_id":"sp01"}`。也可在[独立工作台](https://wakazhangjiahuang.github.io/jiyu-knowledge-studio/workbench/#spoken-sp01)导出交接，交给项目 Skill 或 MCP 校验后再导入。
