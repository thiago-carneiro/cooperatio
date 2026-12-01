# Rubric: A3-T23 scaffold fidelity probe

Frozen before the first review; its sha256 is stored in `07-rubric.sha256`.

## Dimensions

| Dimension | What is measured | 1 | 3 | 5 |
| --- | --- | --- | --- | --- |
| D1 <name> | <measurable statement> | <failing anchor> | <middling anchor> | <passing anchor> |

## Finding severity

| Severity | When |
| --- | --- |
| blocking | <defect that invalidates the target> |
| high | <gap that stops a role from executing a step> |
| medium | <imprecision without a hypothesis mark> |
| low | <style or local readability> |

## Verdict rule

```text
if any blocking finding or any dimension scores <= 2:
    verdict = rejected
else if no high finding and every dimension >= 4:
    verdict = accepted
else:
    verdict = accepted with conditions
```
