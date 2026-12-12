---
id: usb-common-mode-001
scene: usb
tags: [common-mode choke, EMC, differential, filtering]
priority: low
source: General Hardware Design Guidelines (compiled)
---

## Rule

For USB interfaces with strict EMC requirements, a common-mode choke may be placed in series on D+/D− to suppress common-mode noise. Place it after the connector and ESD device and before the host/controller, while preserving 90Ω differential impedance and length matching after the choke. Use a choke specifically rated for high-speed USB (with sufficiently high cutoff frequency); ordinary low-speed chokes degrade the signal. Do not insert one unnecessarily to avoid adding insertion loss.

## Good Example

A high-speed USB device places a USB 2.0 high-speed common-mode choke in series on D+/D− right after the ESD array, maintaining differential impedance and length matching, and passes radiated emissions testing.

## Bad Example

Inserting a general-purpose power common-mode choke on high-speed USB lines, whose large parasitics and low cutoff frequency severely attenuate the signal, causing enumeration failure or frequent disconnects.

## Verification Method

Confirm whether a common-mode choke is actually needed; verify it is rated for high-speed USB; verify differential impedance and length matching before and after the choke.

## Prompt Injection Snippet

For strict EMC requirements, a high-speed USB common-mode choke may be placed on D+/D− (after connector/ESD, before controller) while preserving 90Ω and length matching; never use low-speed chokes, and omit if unnecessary.
