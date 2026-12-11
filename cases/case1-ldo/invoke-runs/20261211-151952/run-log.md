# invoke 建板记录 20261211-151952

- 案例：case1-ldo
- 会话：64b31dcb-842b-4d78-af93-5a994d564379
- 时间：2026-12-11 15:20:31
- 模式：真实客户端调用，返回值为 lceda-pro invoke 原始回包

## 步骤结果

| 步骤 | 结果 | 关键返回 |
|---|---|---|
| ensure_project | 通过 | {"ok": true, "projectId": "848e066b3e674a2fbd3d0660e1e4dabb", "friendlyName": "PCB-K 案例1 LDO 电源板 20261211-151952", "created": true, "documents": []} |
| ensure_schematic | 通过 | {"ok": true, "created": false, "schematicUuid": "cc02e268753b2ae7", "schematicName": "Schematic1", "pageName": "P1", "parentBoardName": "Board1", "allSchematics": ["Schematic1"]} |
| place_parts | 通过 | {"ok": true, "projectId": "848e066b3e674a2fbd3d0660e1e4dabb", "schematicName": "Schematic1", "pageName": "P1", "placed": 7, "total": 7, "results": [{"designator": "J1", "lcsc": "C165948", "x": 800, "y": 1200, "ok": true, |
| wire_nets | 通过 | {"ok": true, "schematicName": "Schematic1", "pageName": "P1", "wired": 24, "total": 24, "results": [{"net": "VIN", "designator": "J1", "pin": "A4B9", "ok": true, "wireId": "54a1fd0b042f74fb", "from": [765, 1245], "to": [ |
| verify_netlist | 通过 | {"ok": true, "pageName": "P1", "componentCount": 7, "pinCount": 30, "pins": {"J1": {"1": "GND", "2": "GND", "3": "GND", "4": "GND", "A1B12": "GND", "A4B9": "VIN", "B8": "", "A5": "CC1", "B7": "", "A6": "", "A7": "", "B6" |
| sync_pcb | 通过 | {"ok": true, "created": false, "pcbUuid": "0cac0476cdc0f22d", "pcbName": "PCB1", "boardName": "Board1", "imported": true, "componentCount": 7, "designators": ["C1", "C2", "C3", "J1", "R1", "R2", "U1"]} |
| drc | 通过 | {"ok": true, "passed": false, "categoryCount": 1, "violationCount": 24, "categories": [{"category": "Connection Error", "count": 24, "sample": "{\"name\":\"Connection Error\",\"list\":[{\"name\":\"VIN\",\"list\":[{\"visi |

## 事实核对

- 工程 UUID：848e066b3e674a2fbd3d0660e1e4dabb，新建：True
- 原理图：Schematic1 / 图页 P1
- 器件放置：7/7 个成功
  - J1（C165948）→ TYPE-C-31-M-12，图元 13b300ea385e6a29
  - C1（C15850）→ CL21A106KAYNNNE_C15850，图元 31efc123265c6d06
  - C3（C14663）→ CC0603KRX7R9BB104，图元 9a35c47b859bc1eb
  - U1（C2891839）→ AMS1117-3.3，图元 fbd9820a8b6c0331
  - C2（C45783）→ CL21A226MAQNNNE，图元 0a713cbc187d8bac
  - R1（C23186）→ 0603WAF5101T5E，图元 7f6541f7ba7d82da
  - R2（C23186）→ 0603WAF5101T5E，图元 cfa6824e3a165b49
- PCB：PCB1（0cac0476cdc0f22d），导入变更 True，板内位号 C1, C2, C3, J1, R1, R2, U1
- DRC：passed=False，类别 1，违规 24
  - Connection Error：24 项
- DRC 未通过：PCB 尚未布线，连接错误属于已知缺口，不得写成通过。
- 连线：24/24 个引脚引出短线成功
- 网表比对：检查 24 个引脚，不符合 0 个

## 未覆盖项（不得视为已完成）

- 原理图只画了 40mil 引出短线并按网络名连通，未按信号流向布局，未做完整走线；
- PCB 只完成器件导入与摆放，未布线、未设板框与叠层，四层板要求未落实；
- 未导出 Gerber/BOM/坐标文件：`sys_FileSystem.saveFile` 会弹保存对话框，无头会话无法交互；
- DRC 结果按客户端回包原样记录，未通过项就是未通过，不得改写成通过。

