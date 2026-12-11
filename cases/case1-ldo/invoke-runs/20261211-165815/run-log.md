# invoke 建板记录 20261211-165815

- 案例：case1-ldo
- 会话：f92c8450-92fe-4cd1-8d51-01f1cde6735c
- 时间：2026-12-11 16:59:25
- 模式：真实客户端调用，返回值为 lceda-pro invoke 原始回包

## 步骤结果

| 步骤 | 结果 | 关键返回 |
|---|---|---|
| ensure_project | 通过 | {"ok": true, "projectId": "cc820502e9b74fee82e1b39af059eae4", "friendlyName": "PCB-K 案例1 LDO 电源板 20261211-165815", "created": true, "documents": []} |
| ensure_schematic | 通过 | {"ok": true, "created": false, "schematicUuid": "2480e13c2a4191eb", "schematicName": "Schematic1", "pageName": "P1", "parentBoardName": "Board1", "allSchematics": ["Schematic1"]} |
| place_parts | 通过 | {"ok": true, "projectId": "cc820502e9b74fee82e1b39af059eae4", "schematicName": "Schematic1", "pageName": "P1", "placed": 7, "total": 7, "results": [{"designator": "J1", "lcsc": "C165948", "x": 800, "y": 1200, "ok": true, |
| wire_nets | 通过 | {"ok": true, "schematicName": "Schematic1", "pageName": "P1", "wired": 24, "total": 24, "results": [{"net": "VIN", "designator": "J1", "pin": "A4B9", "ok": true, "wireId": "407f8e10cb6173bf", "from": [765, 1245], "to": [ |
| verify_netlist | 通过 | {"ok": true, "pageName": "P1", "componentCount": 7, "pinCount": 30, "pins": {"J1": {"1": "GND", "2": "GND", "3": "GND", "4": "GND", "A1B12": "GND", "A4B9": "VIN", "B8": "", "A5": "CC1", "B7": "", "A6": "", "A7": "", "B6" |
| sync_pcb | 通过 | {"ok": true, "created": false, "pcbUuid": "daf3d90f7ea4b88f", "pcbName": "PCB1", "boardName": "Board1", "imported": true, "componentCount": 7, "designators": ["C1", "C2", "C3", "J1", "R1", "R2", "U1"]} |
| board_outline | 通过 | {"ok": true, "primitiveId": "a70644159189a562", "layer": 11, "rect": {"x": 200, "y": 400, "width": 8600, "height": 3000}} |
| stackup | 通过 | {"ok": true, "copperLayers": 4, "setResult": true, "beforeCount": 2, "afterCount": 4, "enabledCopperLayers": [{"id": 1, "name": "Top Layer"}, {"id": 2, "name": "Bottom Layer"}, {"id": 15, "name": "Inner1"}, {"id": 16, "n |
| layout_route | 通过 | {"ok": true, "outlineCount": 1, "layout": {"success": true, "placed": 7, "failed": [], "durationMs": 2555}, "routing": {"success": true, "routedNets": 5, "totalNets": 5, "failedNets": [], "durationMs": 23653}, "connectio |
| drc | 通过 | {"ok": true, "passed": true, "categoryCount": 0, "violationCount": 0, "categories": [], "raw": []} |

## 事实核对

- 工程 UUID：cc820502e9b74fee82e1b39af059eae4，新建：True
- 原理图：Schematic1 / 图页 P1
- 器件放置：7/7 个成功
  - J1（C165948）→ TYPE-C-31-M-12，图元 4ca8e3dc432f7a04
  - C1（C15850）→ CL21A106KAYNNNE_C15850，图元 93bf40fbd2f6af35
  - C3（C14663）→ CC0603KRX7R9BB104，图元 4e6db598c59e763d
  - U1（C2891839）→ AMS1117-3.3，图元 44d070eddbcc09d4
  - C2（C45783）→ CL21A226MAQNNNE，图元 0b64a8d7b95c0a38
  - R1（C23186）→ 0603WAF5101T5E，图元 6c4463ad08f3a0fc
  - R2（C23186）→ 0603WAF5101T5E，图元 ce968f7faa795efd
- PCB：PCB1（daf3d90f7ea4b88f），导入变更 True，板内位号 C1, C2, C3, J1, R1, R2, U1
- 板框：起点 (200, 400)，尺寸 8600×3000（10mil），图元 a70644159189a562
- 铜箔层数：2 → 4，启用层：Top Layer、Bottom Layer、Inner1、Inner2
  - 物理叠层（getStackup）：Top Layer, Bottom Layer，板厚 62.99311199999999 mil
- 自动布局：成功 7 个，失败 0 个
- 自动布线：布通 5/5 个网络，未布通 无
- DRC：passed=True，类别 0，违规 0
- 连线：24/24 个引脚引出短线成功
- 网表比对：检查 24 个引脚，不符合 0 个

## 未覆盖项（不得视为已完成）

- 原理图只画了 40mil 引出短线并按网络名连通，未按信号流向布局，未做完整走线；
- 铜箔层数已设为 4（Top/Bottom/Inner1/Inner2 启用且可布线），自动布线使用 layers 1/2/15/16 含内层；但物理叠层参数（板厚/介质/阻抗）写入接口 savePhysicalStackingConfiguration 为 alpha 且返回 false，getStackup 仍显示 2 铜层，即叠层的物理参数未落实；
- 自动布局与自动布线结果未经人工评审，线宽/间距只达到 DRC 默认规则；
- 未导出 Gerber/BOM/坐标文件：`sys_FileSystem.saveFile` 会弹保存对话框，无头会话无法交互；
- DRC 结果按客户端回包原样记录，未通过项就是未通过，不得改写成通过。

