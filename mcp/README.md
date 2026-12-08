# 技域知识内容整理系统 V10.0.1 MCP

只读 MCP 服务通过 JSON-RPC 2.0 stdio 提供三个工具：

- `search_assets(query)`：检索 V10.0.1 公开资产索引。
- `get_asset(asset_id)`：读取 V10 活动资产元数据与工作台链接。
- `get_v10_contract(confirm)`：返回 V10.0 工程基线、目录、四门与工作台入口。

## 连接与验证
- 默认启动读取仓库本地 `KB-MANIFEST.json`，用于离线连接。
- 使用 `python3 mcp/server.py --online` 时，从 GitHub Raw 读取公开 Manifest 与资产，并逐项校验 SHA-256。
- `scripts/test_mcp_server.py` 会分别验证本地与在线传输、工具清单和资产检索。

MCP 仅提供只读资产访问，不写入仓库、不读取客户私密原件。测试夹具不属于事实源。
