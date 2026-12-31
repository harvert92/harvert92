# Data Center Operations Lab — Server link alert

**Training incident DC-001** (invented environment)

A monitoring alert indicates that the primary network interface of a non-production server has lost link. A second interface still reports up. Redundancy is assumed in the scenario but must be verified before any intervention.

## Sample asset inventory

| Asset ID | Rack | U | Device / link | Simulated status |
| --- | --- | --- | --- | --- |
| LAB-SRV-01 | LAB-R01 | 18–19 | Server NIC A | Link down |
| LAB-SRV-01 | LAB-R01 | 18–19 | Server NIC B | Link up |
| LAB-SW-01 | LAB-R01 | 40 | Switch port A | Link down |
| LAB-SW-02 | LAB-R01 | 39 | Switch port B | Link up |

## Work the incident

1. Acknowledge the alert and check its timestamp, scope and affected services.
2. Match the asset identifier, rack position, interface and switch port against the approved inventory.
3. Check both links, redundancy configuration, monitoring history and recent changes using authorized tools.
4. Investigate possible cable, switch port, transceiver or server interface problems. Do not assume the backup path supports the workload until verified.
5. Document the suspected fault, attach sanitized evidence, and escalate to the responsible team. Follow the site's approval process before replacing or disconnecting anything.
6. If a change is approved, record the exact asset, expected impact, maintenance window, rollback steps and verification tests. Escalate electrical, cooling or other facility issues to qualified personnel.
7. Confirm service health, expected link state and monitoring recovery. Keep the incident open until the responsible owner accepts restoration.

## Change-control practice

- Asset and alert:
- Impact / redundancy:
- Evidence reviewed:
- Proposed change:
- Required approver:
- Rollback plan:
- Post-change checks:
- Closure / escalation:

This is a tabletop exercise. It does not represent work performed inside a live data center.
