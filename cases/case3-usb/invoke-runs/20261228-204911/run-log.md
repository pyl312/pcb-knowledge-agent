# invoke 建板记录 20261228-204911

- 案例：case3-usb
- 会话：cc2f7f9d-152d-4a7c-810f-6d070e21868b
- 时间：2026-12-28 21:00:30
- 模式：真实客户端调用，返回值为 lceda-pro invoke 原始回包

## 步骤结果

| 步骤 | 结果 | 关键返回 |
|---|---|---|
| ensure_project | 通过 | {"ok": true, "projectId": "b92121f5f17840e4abd4c12f5fc26c64", "friendlyName": "PCB-K 案例3 USB-C 设备接口板 20261228-204911", "created": true, "documents": []} |
| ensure_schematic | 通过 | {"ok": true, "created": false, "schematicUuid": "7da2723146caece6", "schematicName": "Schematic1", "pageName": "P1", "parentBoardName": "Board1", "allSchematics": ["Schematic1"]} |
| place_parts | 通过 | {"ok": true, "projectId": "b92121f5f17840e4abd4c12f5fc26c64", "schematicName": "Schematic1", "pageName": "P1", "placed": 9, "total": 9, "results": [{"designator": "J1", "lcsc": "C165948", "x": 800, "y": 2000, "ok": true, |
| wire_nets | 通过 | {"ok": true, "schematicName": "Schematic1", "pageName": "P1", "wired": 36, "total": 36, "results": [{"net": "VBUS_RAW", "designator": "J1", "pin": "A4B9", "ok": true, "wireId": "79618e95ec2e7bd8", "from": [765, 2045], "t |
| verify_netlist | 通过 | {"ok": true, "pageName": "P1", "componentCount": 9, "pinCount": 38, "pins": {"J1": {"1": "GND", "2": "GND", "3": "GND", "4": "GND", "A1B12": "GND", "A4B9": "VBUS_RAW", "B8": "", "A5": "CC1", "B7": "DN", "A6": "DP", "A7": |
| sync_pcb | 通过 | {"ok": true, "created": false, "pcbUuid": "7228acd252fcec66", "pcbName": "PCB1", "boardName": "Board1", "imported": true, "componentCount": 9, "designators": ["C1", "C2", "D1", "D2", "F1", "J1", "J2", "R1", "R2"]} |
| board_outline | 通过 | {"ok": true, "primitiveId": "f583ac7685e2911c", "layer": 11, "rect": {"x": 200, "y": 400, "width": 16000, "height": 10000}} |
| stackup | 通过 | {"ok": true, "copperLayers": 4, "setResult": true, "beforeCount": 2, "afterCount": 4, "enabledCopperLayers": [{"id": 1, "name": "Top Layer"}, {"id": 2, "name": "Bottom Layer"}, {"id": 15, "name": "Inner1"}, {"id": 16, "n |
| layout_route | 失败 | 命令超时（600s） |
| drc | 通过 | {"ok": true, "passed": false, "categoryCount": 1, "violationCount": 36, "categories": [{"category": "Connection Error", "count": 36, "sample": "{\"name\":\"Connection Error\",\"list\":[{\"name\":\"VBUS\",\"list\":[{\"vis |

## 事实核对

- 工程 UUID：b92121f5f17840e4abd4c12f5fc26c64，新建：True
- 原理图：Schematic1 / 图页 P1
- 器件放置：9/9 个成功
  - J1（C165948）→ TYPE-C-31-M-12，图元 1c58a75392ed7e2e
  - R1（C23186）→ 0603WAF5101T5E，图元 7bc26e3d404afeb1
  - R2（C23186）→ 0603WAF5101T5E，图元 49616bb6a0faed63
  - F1（C495359）→ SMD1812P300SLR/24，图元 ecbbc1c4a7cd14d7
  - D1（C111248）→ SMBJ5.0A_C111248，图元 81ac4866d4adbe85
  - C1（C15850）→ CL21A106KAYNNNE_C15850，图元 101b2aa2f1ca70ea
  - C2（C14663）→ CC0603KRX7R9BB104，图元 4775527d37242097
  - D2（C2687116）→ USBLC6-2SC6，图元 b8cb1c0586537317
  - J2（C7423131）→ DS1023-1*4S21，图元 a495aa87085f41ef
- PCB：PCB1（7228acd252fcec66），导入变更 True，板内位号 C1, C2, D1, D2, F1, J1, J2, R1, R2
- 板框：起点 (200, 400)，尺寸 16000×10000（10mil），图元 f583ac7685e2911c
- 铜箔层数：2 → 4，启用层：Top Layer、Bottom Layer、Inner1、Inner2
  - 物理叠层（getStackup）：Top Layer, Bottom Layer，板厚 62.99311199999999 mil
- DRC：passed=False，类别 1，违规 36
  - Connection Error：36 项
- DRC 未通过：PCB 尚未布线，连接错误属于已知缺口，不得写成通过。
- 连线：36/36 个引脚引出短线成功
- 网表比对：检查 36 个引脚，不符合 0 个

## 布线补跑记录（2026-12-28 21:00–21:15，同会话 cc2f7f9d）

原始 build 的 `layout_route` 在 600s CLI 预算内超时（见上）。随后三次补跑均有原始回包留存：

1. **同参数 [1,2,15,16]、1500s 长预算重跑**（`route-retry.json`）：自动布局 9/9（4.4s），布线返回对象缺 `success/successNetsCount` 字段、`failedNets=[]`，首次布线后 DRC Connection Error=36，清线重布并保存；重跑 DRC 仍为 36 项连接错误——**布线几何未提交**。
2. **改用仅 Top/Bottom 层 [1,2]**（`route-layer2-success.json`）：`autoRouting` 504.4s 返回 `success=true，7/7 网络布通，failedNets=[]`，随后 DRC 分组为空并保存。
3. **标准 `drc.js` 复核**（`drc-retry.json`）：`passed=true，categoryCount=0，violationCount=0`。

实物图元计数（`pcb_Primitive*` 只读枚举）：器件 9、走线 Line 102、过孔 Via 6、铺铜 Pour 0、填充 Fill 0、板框 1。

根因判断（如实标注为推断）：stackup 虽把铜箔层数设为 4（Inner1=15/Inner2=16 出现在层列表且 status=1），但物理叠层写入接口为 alpha、`getStackup` 仍显示 2 铜层（见下）；向自动布线传入 [1,2,15,16] 时布线器行为异常（不提交几何），仅传已确证可用的 [1,2] 时正常。案例 2 同参数曾成功（231.6s、12/12），说明该行为存在状态/时序敏感性，后续案例默认先用 [1,2] 并在 run-log 记录。

## 未覆盖项（不得视为已完成）

- 原理图只画了 40mil 引出短线并按网络名连通，未按信号流向布局，未做完整走线；
- 铜箔层数已设为 4（Top/Bottom/Inner1/Inner2），但物理叠层参数（板厚/介质/阻抗）写入接口 savePhysicalStackingConfiguration 为 alpha 且返回 false，getStackup 仍显示 2 铜层，即叠层的物理参数未落实；最终成功的自动布线只在 Top/Bottom（layers [1,2]）完成，[1,2,15,16] 尝试未提交几何（见补跑记录）；
- 自动布局与自动布线结果未经人工评审，线宽/间距只达到 DRC 默认规则；
- 未导出 Gerber/BOM/坐标文件：`sys_FileSystem.saveFile` 会弹保存对话框，无头会话无法交互；
- DRC 结果按客户端回包原样记录，未通过项就是未通过，不得改写成通过。

