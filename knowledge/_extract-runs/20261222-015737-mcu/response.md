{
  "entries": [
    {
      "id": "mcu-power-trace-001",
      "scene": "mcu",
      "tags": ["电源走线", "线宽", "四层板"],
      "priority": "high",
      "rule": "主电源走线宽度不得小于 25 mil，VDD3P3 电源走线宽度不得小于 20 mil，其他电源走线推荐宽度为 10 mil；电源走线应尽量布在内层（非地平面层）并通过过孔连接芯片引脚，主电源走线换层时至少使用 2 个过孔，其他电源走线过孔钻孔直径不得小于电源走线宽度，且电源走线周围应被地铜包围。",
      "example": "四层板中，主电源走线在内层以 ≥25 mil 宽度布线，VDD3P3 走线 ≥20 mil，其他电源走线约 10 mil；换层处主电源使用 2 个以上过孔，过孔钻孔直径不小于对应走线宽度，走线两侧及周围铺满地铜。",
      "counter": "主电源走线宽度小于 25 mil 或 VDD3P3 小于 20 mil；电源走线换层仅用单个过孔或过孔钻孔直径小于走线宽度；电源走线周围无地铜包围，导致载流能力不足、压降增大或耦合干扰。",
      "check": "在 PCB 工具中测量主电源走线、VDD3P3 走线及其他电源走线的实际宽度；统计主电源换层处的过孔数量并测量过孔钻孔直径；检查电源走线所在层及周围地铜包围情况。",
      "inject": "电源走线：主电源 ≥25 mil，VDD3P3 ≥20 mil，其他电源推荐 10 mil；尽量走内层（非地层），换层主电源至少 2 个过孔，过孔钻孔直径 ≥ 走线宽度，电源走线周围用地铜包围。",
      "citation": "The width of the main power traces should be no less than 25 mil. The width of VDD3P3 power traces should be no less than 20 mil. The recommended width of other power traces is 10 mil. Ensure the power traces are surrounded by ground copper."
    },
    {
      "id": "mcu-power-decoupling-001",
      "scene": "mcu",
      "tags": ["去耦电容", "ESD", "电源输入"],
      "priority": "high",
      "rule": "ESD 保护二极管必须靠近电源输入端放置；电源走线进入芯片前必须添加 10 µF 电容，并可并联 0.1 µF 或 1 µF 电容，之后电源走线以星形布局分支以减小不同电源引脚间的耦合；其余电源引脚应放置合适的去耦电容，并在电容地焊盘附近添加地过孔以保证短回流路径。",
      "example": "电源入口处紧邻放置 ESD 二极管，入口走线先经过 10 µF 电容（可并联 0.1 µF/1 µF），再以星形分支到各电源引脚；各电源引脚旁放置去耦电容，电容地焊盘旁打地过孔。",
      "counter": "ESD 二极管远离电源入口；电源进入芯片前无 10 µF 电容或未做星形分支；去耦电容地焊盘附近无地过孔，导致回流路径长、耦合与瞬态干扰增大。",
      "check": "检查 ESD 二极管与电源输入端的距离；确认电源入口至芯片间存在 10 µF 电容及可选并联电容；查看电源分支是否为星形；检查每个去耦电容地焊盘附近是否有地过孔。",
      "inject": "电源入口：ESD 二极管靠近输入端；进芯片前加 10 µF 电容（可并 0.1 µF/1 µF），之后星形分支；其余电源引脚放去耦电容，电容地焊盘旁加地过孔保证短回流。",
      "citation": "Place them close to the power input. Add a 10 µF capacitor before the power trace enters the chip. You can also add a 0.1 µF or 1 µF capacitor in parallel. After that, the power trace can branch out in a star-shaped layout to reduce coupling between different power pins."
    },
    {
      "id": "mcu-ground-via-001",
      "scene": "mcu",
      "tags": ["接地过孔", "地平面", "芯片底部焊盘"],
      "priority": "high",
      "rule": "芯片底部接地焊盘必须通过至少 9 个接地过孔连接到地平面；芯片及周围电路元件的地焊盘必须与地铜皮充分接触，禁止仅通过走线连接。",
      "example": "芯片底部接地焊盘下方布置 ≥9 个接地过孔直连地平面；芯片与周边元件地焊盘直接与大面积地铜皮铺铜接触。",
      "counter": "芯片底部接地焊盘接地过孔少于 9 个；地焊盘仅用细走线连接到地网络而未与地铜皮充分接触，导致接地阻抗高、散热与回流变差。",
      "check": "统计芯片底部接地焊盘上的接地过孔数量是否 ≥9；检查芯片及周边元件地焊盘与地铜皮的接触方式，确认非走线连接。",
      "inject": "芯片底部接地焊盘至少 9 个接地过孔连到地平面；芯片及周边元件地焊盘必须与地铜皮充分接触，不得仅用走线连接。",
      "citation": "The ground pad at the bottom of the chip should be connected to the ground plane through at least nine ground vias."
    },
    {
      "id": "mcu-crystal-layout-002",
      "scene": "mcu",
      "tags": ["晶振", "时钟走线", "地平面"],
      "priority": "high",
      "rule": "晶振必须远离时钟引脚放置，间距至少 2.0 mm；时钟输入/输出走线禁止打过孔；与晶振串联的元件应靠近芯片侧放置，外部匹配电容应放在晶振两侧（优选时钟走线末端）且不直接连接串联元件；晶振下方禁止走高频数字信号线（最好不走任何信号线），晶振周围应保证完整、干净的大面积地平面，并远离大电感等磁性元件。",
      "example": "晶振与时钟引脚间距 ≥2.0 mm，时钟走线全程无过孔；串联元件紧靠芯片侧，匹配电容置于晶振两侧且地焊盘靠近晶振地焊盘；晶振下方无信号走线，周围铺完整地铜并远离大电感。",
      "counter": "晶振距时钟引脚小于 2.0 mm；时钟走线打过孔换层；晶振下方走高频数字信号线；晶振附近放置大电感等磁性元件或地平面不完整，导致时钟干扰与射频性能下降。",
      "check": "测量晶振与时钟引脚间距是否 ≥2.0 mm；检查时钟输入/输出走线是否有过孔；查看晶振下方及周围是否有信号走线、地平面是否完整；确认晶振附近无大电感等磁性元件。",
      "inject": "晶振距时钟引脚 ≥2.0 mm；时钟走线禁止过孔；串联元件靠芯片侧，匹配电容放晶振两侧且不直连串联元件；晶振下方禁走高频数字线（最好无信号线），周围完整地平面并远离磁性元件。",
      "citation": "The crystal should be placed far from the clock pin to avoid interference on the chip. The gap should be at least 2.0 mm."
    }
  ]
}
