---
id: scene-topic-001          # Unique ID: scene-topic-number
scene: power                 # power / mcu / usb
tags: [tag1, tag2]           # Used for rule-matching retrieval
priority: high               # high / medium / low
source: General Hardware Design Guidelines (compiled)
---

## Rule

Describe what is "required/prohibited" in a single actionable constraint, including quantifiable thresholds (distance, trace width, count, etc.).

## Good Example

Describe a specific practice that complies with the rule, including observable details such as relative component placement, routing, and vias whenever possible.

## Bad Example

Describe common violations and their consequences so they can be easily spotted during review.

## Verification Method

Provide actionable verification steps: which two points to measure, which layer to inspect, and what counts to check.

## Prompt Injection Snippet

Concise constraint text for the Agent to concatenate directly into prompts during the corresponding design stage.
