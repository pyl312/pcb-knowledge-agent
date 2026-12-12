---
id: usb-vbus-cap-001
scene: usb
tags: [VBUS, input capacitor, power, filtering]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

USB VBUS input must have adequate bulk/filter capacitance: place a ≥10μF bulk capacitor plus a 100nF high-frequency decoupling capacitor right next to the connector, rated at ≥1.5× the input voltage (≥10V for a 5V system). Place the capacitors after the connector and before downstream circuitry with a short ground return path.

## Good Example

10μF/16V plus 100nF are placed within 1mm of the USB-C receptacle VBUS pin before feeding the LDO/downstream circuit, keeping voltage stable during hot-plugging and load transients.

## Bad Example

Putting only a single 100nF capacitor on VBUS before downstream stages, causing voltage collapse and brownout resets during hot-plug or load steps; or using 6.3V-rated capacitors with poor long-term margin.

## Verification Method

Confirm VBUS has ≥10μF bulk capacitance + 100nF locally rated ≥1.5× input voltage; verify placement between connector and downstream stage with a short ground path.

## Prompt Injection Snippet

Place ≥10μF bulk cap + 100nF decoupling right at VBUS rated ≥1.5× input voltage, positioned after the connector and before downstream circuits with a short GND return.
