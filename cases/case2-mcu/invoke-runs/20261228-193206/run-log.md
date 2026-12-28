# invoke 建板记录 20261228-193206

- 案例：case2-mcu
- 会话：f517d6d9-3b68-494f-a85f-299220b3585e
- 时间：2026-12-28 19:36:58
- 模式：真实客户端调用，返回值为 lceda-pro invoke 原始回包

## 步骤结果

| 步骤 | 结果 | 关键返回 |
|---|---|---|
| ensure_project | 通过 | {"ok": true, "projectId": "bdd960141b9c45f8b32ac9dd54c17866", "friendlyName": "PCB-K 案例2 MCU 最小系统板 20261228-193206", "created": true, "documents": []} |
| ensure_schematic | 通过 | {"ok": true, "created": false, "schematicUuid": "80e598f403f4d57a", "schematicName": "Schematic1", "pageName": "P1", "parentBoardName": "Board1", "allSchematics": ["Schematic1"]} |
| place_parts | 通过 | {"ok": true, "projectId": "bdd960141b9c45f8b32ac9dd54c17866", "schematicName": "Schematic1", "pageName": "P1", "placed": 22, "total": 22, "results": [{"designator": "J1", "lcsc": "C165948", "x": 800, "y": 1600, "ok": tru |
| wire_nets | 通过 | {"ok": true, "schematicName": "Schematic1", "pageName": "P1", "wired": 71, "total": 71, "results": [{"net": "VIN", "designator": "J1", "pin": "A4B9", "ok": true, "wireId": "4ba973fca7b874b4", "from": [765, 1645], "to": [ |
| verify_netlist | 通过 | {"ok": true, "pageName": "P1", "componentCount": 22, "pinCount": 110, "pins": {"J1": {"1": "GND", "2": "GND", "3": "GND", "4": "GND", "A1B12": "GND", "A4B9": "VIN", "B8": "", "A5": "CC1", "B7": "", "A6": "", "A7": "", "B |
| sync_pcb | 通过 | {"ok": true, "created": false, "pcbUuid": "45371c565c56d1b0", "pcbName": "PCB1", "boardName": "Board1", "imported": true, "componentCount": 22, "designators": ["C1", "C10", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", |
| board_outline | 通过 | {"ok": true, "primitiveId": "41a40b4512e7b7ea", "layer": 11, "rect": {"x": 200, "y": 400, "width": 16000, "height": 10000}} |
| stackup | 通过 | {"ok": true, "copperLayers": 4, "setResult": true, "beforeCount": 2, "afterCount": 4, "enabledCopperLayers": [{"id": 1, "name": "Top Layer"}, {"id": 2, "name": "Bottom Layer"}, {"id": 15, "name": "Inner1"}, {"id": 16, "n |
| layout_route | 通过 | {"ok": true, "outlineCount": 1, "layout": {"success": true, "placed": 22, "failed": [], "durationMs": 3674}, "routing": {"success": true, "routedNets": 12, "totalNets": 12, "failedNets": [], "durationMs": 231648}, "conne |
| drc | 通过 | {"ok": true, "passed": true, "categoryCount": 0, "violationCount": 0, "categories": [], "raw": []} |

## 事实核对

- 工程 UUID：bdd960141b9c45f8b32ac9dd54c17866，新建：True
- 原理图：Schematic1 / 图页 P1
- 器件放置：22/22 个成功
  - J1（C165948）→ TYPE-C-31-M-12，图元 ff639e42546a4564
  - R1（C23186）→ 0603WAF5101T5E，图元 5068a4b9776919c6
  - R2（C23186）→ 0603WAF5101T5E，图元 7fe5defba0a63dd7
  - C1（C15850）→ CL21A106KAYNNNE_C15850，图元 4079c7d692b19740
  - U2（C2891839）→ AMS1117-3.3，图元 b6c7af5be8d850af
  - C2（C45783）→ CL21A226MAQNNNE，图元 eaae503d24f475ff
  - U1（C3001172）→ CH32V203C8T6，图元 6bc6944c69f7350b
  - FB1（C1002）→ GZ1608D601TF，图元 cd432c344b6b850a
  - C6（C14663）→ CC0603KRX7R9BB104，图元 b028bb94598a29f6
  - C7（C15849）→ CL10A105KB8NNNC，图元 13f93e17994aacad
  - C3（C14663）→ CC0603KRX7R9BB104，图元 163de9e999af6395
  - C4（C14663）→ CC0603KRX7R9BB104，图元 a0358cb17b0d7ad0
  - C5（C14663）→ CC0603KRX7R9BB104，图元 6666ec8a2c3bcdc9
  - C8（C14663）→ CC0603KRX7R9BB104，图元 078c87e3fcdd9f1b
  - R3（C25804）→ 0603WAF1002T5E，图元 a62a060e6ed179fc
  - SW1（C49234124）→ HX 3x4x2-2P-1.6N TACTILE SWITCH，图元 bcd48cfc187de0ed
  - R4（C25804）→ 0603WAF1002T5E，图元 7bcc60627d5a08fc
  - SW2（C49234124）→ HX 3x4x2-2P-1.6N TACTILE SWITCH，图元 eed6f7e25a1c7514
  - Y1（C9002）→ X322512MSB4SI，图元 93f99544f7b9cad2
  - C9（C167408）→ 06035A330GAT2A，图元 4c1d8e806e294f81
  - C10（C167408）→ 06035A330GAT2A，图元 7e5ecbf2b7de22cd
  - J2（C7423131）→ DS1023-1*4S21，图元 a4775b4ef505d6c2
- PCB：PCB1（45371c565c56d1b0），导入变更 True，板内位号 C1, C10, C2, C3, C4, C5, C6, C7, C8, C9, FB1, J1, J2, R1, R2, R3, R4, SW1, SW2, U1, U2, Y1
- 板框：起点 (200, 400)，尺寸 16000×10000（10mil），图元 41a40b4512e7b7ea
- 铜箔层数：2 → 4，启用层：Top Layer、Bottom Layer、Inner1、Inner2
  - 物理叠层（getStackup）：Top Layer, Bottom Layer，板厚 62.99311199999999 mil
- 自动布局：成功 22 个，失败 0 个
- 自动布线：布通 12/12 个网络，未布通 无
- DRC：passed=True，类别 0，违规 0
- 连线：71/71 个引脚引出短线成功
- 网表比对：检查 71 个引脚，不符合 0 个

## 未覆盖项（不得视为已完成）

- 原理图只画了 40mil 引出短线并按网络名连通，未按信号流向布局，未做完整走线；
- 铜箔层数已设为 4（Top/Bottom/Inner1/Inner2 启用且可布线），自动布线使用 layers 1/2/15/16 含内层；但物理叠层参数（板厚/介质/阻抗）写入接口 savePhysicalStackingConfiguration 为 alpha 且返回 false，getStackup 仍显示 2 铜层，即叠层的物理参数未落实；
- 自动布局与自动布线结果未经人工评审，线宽/间距只达到 DRC 默认规则；
- 未导出 Gerber/BOM/坐标文件：`sys_FileSystem.saveFile` 会弹保存对话框，无头会话无法交互；
- DRC 结果按客户端回包原样记录，未通过项就是未通过，不得改写成通过。

