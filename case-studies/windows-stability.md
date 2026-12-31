# Case study — Windows workstation stability

**Status:** Root cause unconfirmed. Warranty replacement approved at the time of the case.

## Problem

A Windows gaming workstation experienced intermittent restarts, crashes and blue screens during everyday use and gaming. The aim was to isolate the cause without guessing or making unnecessary hardware changes.

## Evidence and interpretation

| Observation | Interpretation |
| --- | --- |
| PAGE_FAULT_IN_NONPAGED_AREA (0x50) | Windows attempted to access invalid memory. Several hardware and software causes are possible. |
| MEMORY_MANAGEMENT (0x1A) and a memory-corruption bucket | Memory integrity was a strong lead. The crash signature alone does not identify a failed RAM module. |
| DISM and SFC reported no detected corruption | The targeted Windows integrity checks did not reveal corruption at that point. Other faults remained possible. |
| A short memory test ran | A short test cannot exclude intermittent memory errors. |
| Restart behavior persisted | Evidence was insufficient to declare the workstation stable. |

## Troubleshooting approach

1. Record failure symptoms and collect Windows crash information.
2. Compare stop codes and failure timing across incidents.
3. Check Windows system integrity and review memory-test results.
4. Keep firmware, drivers, RAM, processor, power delivery and storage as distinct hypotheses.
5. Avoid labeling an individual component defective without repeatable evidence.
6. Escalate through warranty support once instability interferes with normal use and further testing becomes impractical.

## Outcome

The system went through warranty evaluation and a replacement was approved. The original root cause remained unconfirmed. Replacement approval alone does not establish which component failed.

## How I would verify the replacement

Establish a clean baseline, confirm normal temperatures, reproduce representative everyday and gaming workloads, review system events and document any recurring failure. If repeat failures occur, investigate them using controlled changes and recorded results.

## Skills demonstrated

- Windows crash triage and evidence collection
- System-integrity and memory-testing concepts
- Hypothesis-driven troubleshooting
- Clear documentation, escalation and verification planning

This portfolio summary excludes raw crash dumps, account information, serial numbers, and support-ticket details.
