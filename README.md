# Cyber-Resilient Avionics Bus

Defensive avionics-message integrity simulator for a fictional research aircraft. It demonstrates authenticated framing, sequence validation, replay rejection, and health monitoring on a software-only bus.

## Features
- Structured message frames with source, sequence, payload, and timestamp
- HMAC-SHA256 integrity tags using demo keys
- Per-source replay/out-of-order detection
- Allowed-message schema validation
- Bus-health counters and audit report
- Tests and CI

```mermaid
flowchart LR
 P[Avionics Producers] --> F[Authenticated Frames]
 F --> V[Integrity + Sequence Validator]
 V --> B[Accepted Bus Stream]
 V --> A[Audit / Rejection Metrics]
```

Run `python bus.py --output artifacts` and `python -m unittest discover -s tests -v`.

Educational defensive design only. Demo keys and messages are synthetic; this is not certified avionics software.