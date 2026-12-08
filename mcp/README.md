# 技域 V10 MCP（只读）

版本 10.0.1。默认从本地 KB-MANIFEST.json 读取并核对 SHA-256；加 --online 时读取 GitHub Raw main 分支并核验。

```bash
python3 mcp/server.py
python3 mcp/server.py --online
```

工具：search_assets(query)、get_asset(asset_id)、get_v10_contract(confirm)、validate_spoken_handoff(payload)。最后一个仅为历史 sp01 兼容入口，因原始来源与盲审缺失而返回 BLOCKED。

MCP 只读，不提供写仓库或读取客户私密原件的工具。V8 归档不进入默认 V10 执行路径。
