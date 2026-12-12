---
id: mcu-analog-power-001
scene: mcu
tags: [VDDA, analog power, ferrite bead, filtering]
priority: medium
source: General Hardware Design Guidelines (compiled)
---

## Rule

When using the MCU's internal ADC/DAC, isolate and filter analog supply VDDA/VREF from digital VDD: feed VDDA from VDD through a ferrite bead (e.g., 600Ω@100MHz) or 0Ω resistor with local 100nF and 1μF decoupling to ground, and connect analog ground and digital ground at a single point near the IC. Never connect VDDA directly to a noisy digital power rail without filtering.

## Good Example

VDD feeds VDDA through a BLM18 ferrite bead with local 100nF + 1μF decoupling on VDDA; AGND and GND tie together at a single point beneath the IC, yielding stable, low-noise ADC conversions.

## Bad Example

Connecting VDDA directly to a digital 3.3V rail carrying switching ripple with no ferrite bead or decoupling, resulting in jittery ADC readings and severely degraded accuracy.

## Verification Method

Confirm a ferrite bead/0Ω resistor and 100nF + 1μF decoupling exist between VDD and VDDA; verify the single-point AGND-to-GND connection; measure whether ADC noise meets requirements.

## Prompt Injection Snippet

When using ADC/DAC, feed VDDA from VDD through a ferrite bead/0Ω with local 100nF + 1μF decoupling; tie AGND and GND at a single point; never connect VDDA directly to unfiltered digital power.
