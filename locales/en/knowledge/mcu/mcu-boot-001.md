---
id: mcu-boot-001
scene: mcu
tags: [BOOT, startup, pull-down, minimum system]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

MCU boot configuration pins such as BOOT0 (and BOOT1 where applicable) must have a deterministic default logic level: pull BOOT0 to ground through a 10kΩ resistor to boot from main Flash; if system memory boot (UART/USB bootloader) is needed, pull BOOT0 high via a jumper or button. Never leave BOOT pins floating, or boot source selection on power-up will be indeterminate and firmware may randomly fail to run.

## Good Example

BOOT0 is pulled down to GND via 10kΩ for normal Flash boot on power-up; a jumper header is provided on board to pull BOOT0 to 3.3V when UART flashing is required.

## Bad Example

Leaving BOOT0 floating so boards boot intermittently with low production yield; or pulling BOOT0 permanently high to VDD so the MCU always enters the system bootloader instead of user firmware.

## Verification Method

Verify BOOT0 has a 10kΩ pull-down; confirm the jumper/button design for entering bootloader mode; measure BOOT0 logic low during normal power-up.

## Prompt Injection Snippet

Pull BOOT0 to GND via 10kΩ for Flash boot, and use a jumper/button to pull high for bootloader mode; never leave BOOT pins floating or pulled high by default.
