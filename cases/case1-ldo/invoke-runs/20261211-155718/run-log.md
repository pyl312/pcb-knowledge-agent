# invoke 建板记录 20261211-155718

- 案例：case1-ldo
- 会话：dd3fb54d-9777-4d13-b3c1-77bc5752b048
- 时间：2026-12-11 15:58:23
- 模式：真实客户端调用，返回值为 lceda-pro invoke 原始回包

## 步骤结果

| 步骤 | 结果 | 关键返回 |
|---|---|---|
| ensure_project | 通过 | {"ok": true, "projectId": "5f155ad80cad4a6f8113685b59960d41", "friendlyName": "PCB-K 案例1 LDO 电源板 20261211-155718", "created": true, "documents": []} |
| ensure_schematic | 通过 | {"ok": true, "created": false, "schematicUuid": "432914400d0b3424", "schematicName": "Schematic1", "pageName": "P1", "parentBoardName": "Board1", "allSchematics": ["Schematic1"]} |
| place_parts | 通过 | {"ok": true, "projectId": "5f155ad80cad4a6f8113685b59960d41", "schematicName": "Schematic1", "pageName": "P1", "placed": 7, "total": 7, "results": [{"designator": "J1", "lcsc": "C165948", "x": 800, "y": 1200, "ok": true, |
| wire_nets | 通过 | {"ok": true, "schematicName": "Schematic1", "pageName": "P1", "wired": 24, "total": 24, "results": [{"net": "VIN", "designator": "J1", "pin": "A4B9", "ok": true, "wireId": "91daf7aeb9bf686b", "from": [765, 1245], "to": [ |
| verify_netlist | 通过 | {"ok": true, "pageName": "P1", "componentCount": 7, "pinCount": 30, "pins": {"J1": {"1": "GND", "2": "GND", "3": "GND", "4": "GND", "A1B12": "GND", "A4B9": "VIN", "B8": "", "A5": "CC1", "B7": "", "A6": "", "A7": "", "B6" |
| sync_pcb | 通过 | {"ok": true, "created": false, "pcbUuid": "58d4e069ae3c2058", "pcbName": "PCB1", "boardName": "Board1", "imported": true, "componentCount": 7, "designators": ["C1", "C2", "C3", "J1", "R1", "R2", "U1"]} |
| board_outline | 通过 | {"ok": true, "primitiveId": "2a28cb0ebc8bfb8c", "layer": 11, "rect": {"x": 200, "y": 400, "width": 8600, "height": 3000}} |
| layout_route | 通过 | {"ok": true, "outlineCount": 1, "layout": {"success": true, "placed": 7, "failed": [], "durationMs": 2172}, "routing": {"success": true, "routedNets": 5, "totalNets": 5, "failedNets": [], "durationMs": 15899}, "saved": t |
| drc | 通过 | {"ok": true, "passed": true, "categoryCount": 0, "violationCount": 0, "categories": [], "raw": []} |

## 事实核对

- 工程 UUID：5f155ad80cad4a6f8113685b59960d41，新建：True
- 原理图：Schematic1 / 图页 P1
- 器件放置：7/7 个成功
  - J1（C165948）→ TYPE-C-31-M-12，图元 084fc962f453eff1
  - C1（C15850）→ CL21A106KAYNNNE_C15850，图元 99a563deae45f472
  - C3（C14663）→ CC0603KRX7R9BB104，图元 5e2a794509a16047
  - U1（C2891839）→ AMS1117-3.3，图元 f842034d9c067550
  - C2（C45783）→ CL21A226MAQNNNE，图元 aba047a336e70261
  - R1（C23186）→ 0603WAF5101T5E，图元 5dfae2e13a065f41
  - R2（C23186）→ 0603WAF5101T5E，图元 0e84fc4b70d4c326
- PCB：PCB1（58d4e069ae3c2058），导入变更 True，板内位号 C1, C2, C3, J1, R1, R2, U1
- 板框：起点 (200, 400)，尺寸 8600×3000（10mil），图元 2a28cb0ebc8bfb8c
- 自动布局：成功 7 个，失败 0 个
- 自动布线：布通 5/5 个网络，未布通 无
- DRC：passed=True，类别 0，违规 0
- 连线：24/24 个引脚引出短线成功
- 网表比对：检查 24 个引脚，不符合 0 个

## 未覆盖项（不得视为已完成）

- 原理图只画了 40mil 引出短线并按网络名连通，未按信号流向布局，未做完整走线；
- PCB 只在顶层/底层两层布线，未配置四层叠层，案例要求的四层板未落实；
- 自动布局与自动布线结果未经人工评审，线宽/间距只达到 DRC 默认规则；
- 未导出 Gerber/BOM/坐标文件：`sys_FileSystem.saveFile` 会弹保存对话框，无头会话无法交互；
- DRC 结果按客户端回包原样记录，未通过项就是未通过，不得改写成通过。

