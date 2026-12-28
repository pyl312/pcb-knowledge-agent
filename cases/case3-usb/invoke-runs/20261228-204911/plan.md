# invoke 建板计划

- 工程友好名：PCB-K 案例3 USB-C 设备接口板 20261228-204911
- 工程名：pcb-k-case3-usb-20261228-204911
- 会话：cc2f7f9d-152d-4a7c-810f-6d070e21868b
- 器件数：9

| 步骤 | 脚本 | 结果 |
|---|---|---|
| ensure_project | ensure_project.js | 通过 |
| ensure_schematic | ensure_schematic.js | 通过 |
| place_parts | place_parts.js | 通过 |
| wire_nets | wire_nets.js | 通过 |
| verify_netlist | verify_netlist.js | 通过 |
| sync_pcb | sync_pcb.js | 通过 |
| board_outline | board_outline.js | 通过 |
| stackup | stackup.js | 通过 |
| layout_route | layout_route.js | 失败（命令超时（600s）） |
| drc | drc.js | 通过 |

## 器件清单

| 位号 | 立创编号 | X | Y |
|---|---|---|---|
| J1 | C165948 | 800 | 2000 |
| R1 | C23186 | 2200 | 2700 |
| R2 | C23186 | 2200 | 1300 |
| F1 | C495359 | 3600 | 3200 |
| D1 | C111248 | 3600 | 1200 |
| C1 | C15850 | 4800 | 3200 |
| C2 | C14663 | 4800 | 2100 |
| D2 | C2687116 | 6400 | 2200 |
| J2 | C7423131 | 13000 | 2000 |

## 网络清单

| 网络 | 引脚 |
|---|---|
| VBUS_RAW | J1.A4B9、J1.B4A9、F1.1 |
| VBUS | F1.2、D1.1、D2.5、C1.2、C2.2、J2.1 |
| GND | J1.A1B12、J1.B1A12、J1.1、J1.2、J1.3、J1.4、D1.2、D2.2、C1.1、C2.1、R1.2、R2.2、J2.4 |
| CC1 | J1.A5、R1.1 |
| CC2 | J1.B5、R2.1 |
| DP | J1.A6、J1.B6、D2.1、D2.6、J2.3 |
| DN | J1.A7、J1.B7、D2.3、D2.4、J2.2 |

