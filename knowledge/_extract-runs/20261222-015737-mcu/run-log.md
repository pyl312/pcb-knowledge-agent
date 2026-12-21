# 提炼记录 20261222-015737-mcu

- 来源文件：esp32c3-pcb-layout-excerpt.md（3035 字符）
- 场景：mcu
- 厂商/模型：deepseek / deepseek-chat
- 参数：temperature 0.2，max_tokens 4096，最多 4 条
- 提示词 SHA-1（前 12 位）：d5f9999a9742
- 提炼前知识库条目数：30
- 时间：2026-12-22 01:57:37

## 调用

命令：python -m agent extract --source knowledge\_sources\esp32c3-pcb-layout-excerpt.md --scene mcu --model deepseek

模型返回 3536 字符，已写入 response.md。

## 结果

写入 4 条：

- `mcu-power-trace-001`（high）→ knowledge\mcu\mcu-power-trace-001.md；citation 已在原文匹配
- `mcu-power-decoupling-001`（high）→ knowledge\mcu\mcu-power-decoupling-001.md；citation 已在原文匹配
- `mcu-ground-via-001`（high）→ knowledge\mcu\mcu-ground-via-001.md；citation 已在原文匹配
- `mcu-crystal-layout-002`（high）→ knowledge\mcu\mcu-crystal-layout-002.md；citation 已在原文匹配

## 注意

- 提炼条目为 AI 起草，未经人工审核，使用前请对照 `citation` 与资料原文复核；
- 若 `citation` 未在原文匹配，说明模型引用不可信，应优先复核该条或删除；
- 新增条目后请重新运行 `python -m agent selfcheck` 并更新 `knowledge/README.md` 索引。
