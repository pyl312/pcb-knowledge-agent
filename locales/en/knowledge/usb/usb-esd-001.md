---
id: usb-esd-001
scene: usb
tags: [ESD, protection, connector, TVS]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

Exposed USB interface signals including D+/D−, VBUS, and CC must have ESD protection (TVS / ESD array) placed directly adjacent to the connector so signals pass through the protection device before reaching downstream circuitry. Keep the ESD device's ground return path short with local ground vias to avoid high-inductance discharge paths.

## Good Example

A dedicated USB ESD array sits within 1–2mm of the USB-C receptacle; D+/D− route through the ESD pads first on their way to the controller, and the ESD ground pin drops via an adjacent ground via, passing contact-discharge ESD testing.

## Bad Example

Placing the ESD array next to the MCU 30mm away from the connector so ESD energy couples along the trace and damages downstream IC pins before reaching the clamp.

## Verification Method

Confirm D+/D−/VBUS/CC all have ESD protection positioned between the connector and downstream ICs and right next to the connector; verify a short ESD ground path with adjacent vias.

## Prompt Injection Snippet

Add ESD protection on USB D+/D−/VBUS/CC right next to the connector, routing through the protection device before downstream ICs; keep the ESD ground path short with local vias.
