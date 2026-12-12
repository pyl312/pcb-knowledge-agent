---
id: usb-diff-length-001
scene: usb
tags: [USB, differential, length matching, intra-pair]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

The USB D+ and D− differential pair must be intra-pair length-matched within 0.15mm (~6mil). Perform serpentine length compensation right at the discontinuity rather than placing repeated long meander sections in the middle of the pair. Keep clearance between the differential pair and other signals ≥2× the intra-pair trace spacing to minimize crosstalk.

> **Numeric Caveat**: 0.15mm is a conservative recommendation; typical acceptable USB 2.0 intra-pair skew is on the order of ≤0.5mm. Determine exact limits from the controller/connector interface specification and stackup; follow the stricter 0.15mm target when feasible, without claiming 0.15mm is a protocol-mandated limit.

## Good Example

D+/D− length mismatch is <0.1mm using a short serpentine jog near the connector pins, with ≥2W clearance to adjacent signals and a clean high-speed eye diagram.

## Bad Example

D+ is 2mm longer than D− with no compensation, creating excessive intra-pair skew; or placing large dense serpentine meanders mid-route, disrupting impedance continuity and degrading signal integrity.

## Verification Method

Use the PCB tool's length/skew checker to confirm |L(D+) − L(D−)| ≤0.15mm; inspect meander location and spacing to adjacent signals.

## Prompt Injection Snippet

Length-match USB D+/D− within ≤0.15mm (conservative target; ~0.5mm is typically acceptable for USB 2.0—defer to controller specs); compensate near discontinuities without long mid-route meanders; keep ≥2× spacing to other signals.
