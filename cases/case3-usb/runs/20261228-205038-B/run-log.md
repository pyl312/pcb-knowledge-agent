# 运行记录 20261228-205038-B

- 案例：case3-usb
- 分组：B（注入知识库）
- 模式：design
- 场景：usb
- 厂商/模型：deepseek / deepseek-chat
- 温度：0.2，max_tokens：4096
- 提示词 SHA-1（前 12 位）：32bb452f4f50
- 注入规则：usb-diff-length-001, usb-diff-impedance-001, usb-diff-routing-001, usb-esd-001, usb-cc-resistor-001, usb-vbus-cap-001, usb-shield-ground-001, power-input-protection-001, power-trace-width-001, mcu-power-trace-001, power-ground-plane-001
- 时间：2026-12-28 20:50:38

## 调用

命令：python -m agent run --case case3-usb --model deepseek --knowledge on --mode design

## 结果

模型返回 5815 字符，已写入 response.md。
