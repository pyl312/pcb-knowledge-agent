# invoke 建板计划

- 工程友好名：PCB-K 案例1 LDO 电源板 20261211-165815
- 工程名：pcb-k-case1-ldo-20261211-165815
- 会话：f92c8450-92fe-4cd1-8d51-01f1cde6735c
- 器件数：7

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
| layout_route | layout_route.js | 通过 |
| drc | drc.js | 通过 |

## 器件清单

| 位号 | 立创编号 | X | Y |
|---|---|---|---|
| J1 | C165948 | 800 | 1200 |
| C1 | C15850 | 2400 | 1200 |
| C3 | C14663 | 3600 | 1200 |
| U1 | C2891839 | 4800 | 1200 |
| C2 | C45783 | 6200 | 1200 |
| R1 | C23186 | 7400 | 1200 |
| R2 | C23186 | 7400 | 1800 |

## 网络清单

| 网络 | 引脚 |
|---|---|
| VIN | J1.A4B9、J1.B4A9、C1.2、C3.2、U1.3 |
| GND | J1.A1B12、J1.B1A12、J1.1、J1.2、J1.3、J1.4、C1.1、C3.1、U1.1、C2.2、R1.2、R2.2 |
| +3V3 | U1.2、U1.4、C2.1 |
| CC1 | J1.A5、R1.1 |
| CC2 | J1.B5、R2.1 |

