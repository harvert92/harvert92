# Enterprise IT Home Lab

**Status: Phase 1 starter design — device configuration and connectivity tests still to be performed by the learner.**

Build a fictional company's isolated infrastructure, with a focus on the practical work of network technicians, system administrators and data center technicians. No company or production systems are involved. Start with Packet Tracer; real virtual machines will be a separate phase.

## Roadmap

| Phase | Deliverable | Status |
| --- | --- | --- |
| 1 | VLANs, addressing, router-on-a-stick and incident troubleshooting | Starter configuration prepared; learner execution pending |
| 2 | Isolated Linux and Windows virtual machines, users and services | Planned |
| 3 | Ansible inventory, read-only checks and idempotent configuration in isolated VMs | Planned |
| 4 | Local monitoring, ticket handling and evidence-based incident reports | Planned |

## Phase 1 — Build the company's network

Allow 45–60 minutes. Use Cisco Packet Tracer with a new, empty topology. This is intentionally a simulation with no external uplink. The private IPv4 addresses are examples and must not be applied to your real network.

### Equipment

- One Cisco 1941 router (LAB-R1)
- One Cisco 2960 switch (LAB-SW1)
- Two PC-PT devices and one Server-PT device
- Four copper straight-through connections

```mermaid
flowchart TD
  R["LAB-R1 — 1941 router<br/>G0/0.10, .20, .30"]
  S["LAB-SW1 — 2960 switch"]
  R ---|"802.1Q trunk G0/0 ↔ G0/1"| S
  S ---|"Fa0/1 · VLAN 10"| A["Staff-PC<br/>10.77.10.10/24"]
  S ---|"Fa0/2 · VLAN 20"| B["IT-PC<br/>10.77.20.10/24"]
  S ---|"Fa0/3 · VLAN 30"| C["Lab-Server<br/>10.77.30.10/24"]
```

### Addressing

| Endpoint | VLAN | Static IP | Mask | Gateway |
| --- | --- | --- | --- | --- |
| Staff-PC | 10 (STAFF) | 10.77.10.10 | 255.255.255.0 | 10.77.10.1 |
| IT-PC | 20 (IT) | 10.77.20.10 | 255.255.255.0 | 10.77.20.1 |
| Lab-Server | 30 (SERVERS) | 10.77.30.10 | 255.255.255.0 | 10.77.30.1 |

Keep DNS empty for now. The router's three subinterfaces are configured with the gateway addresses. Endpoint addresses are also available in [address-plan.csv](address-plan.csv).

### Configure

1. Place and name the five devices. Cable each endpoint's FastEthernet0 to its labeled switch port, and router G0/0 to switch G0/1.
2. On LAB-SW1, open CLI, press Enter and apply [switch-config.txt](switch-config.txt) line by line.
3. On LAB-R1, open CLI. If prompted about the initial configuration dialog, answer no. Apply [router-config.txt](router-config.txt) line by line.
4. On each PC or Server, open Desktop > IP Configuration and set the static IP address, subnet mask and default gateway from the table.
5. Wait for links to settle and check that the displayed port names match the design. If your Packet Tracer model uses different interface names, adapt them consistently.

The switch divides the network into three VLANs; the trunk carries tagged traffic for all three. The router's separate logical interfaces route packets between networks. The baseline has no inter-VLAN firewall policy: every VLAN can route to the others. This is not a production security configuration. No internet route, NAT, DHCP or DNS service is included.

### Verify before saving

On the switch (privileged EXEC):

```
show vlan brief
show interfaces trunk
```

On the router:

```
show ip interface brief
show ip route
```

From Staff-PC's Desktop > Command Prompt:

```
ping 10.77.10.1
ping 10.77.20.10
ping 10.77.30.10
```

Expected: the access ports belong to VLANs 10/20/30, the trunk permits them, the router subinterfaces are up/up with connected routes, and the three pings succeed. The initial ping may lose a packet during address resolution; retry once. Record the actual results, not the expected results, in [evidence.md](evidence.md).

Once the baseline succeeds, enter `copy running-config startup-config` separately on both network devices and accept the default destination when prompted. Save the Packet Tracer project as `enterprise-phase1-baseline.pkt` on your computer. Work on a separate copy for the incident exercise.

### Practice incident INC-001 — Staff cannot reach other VLANs

In your incident copy only, change Staff-PC's gateway to 10.77.10.254 (an unused address). Leave all other settings alone.

- Compare a ping to the real gateway (10.77.10.1) with a ping to IT-PC (10.77.20.10).
- Inspect the PC IP settings. Record what differs from the documented address plan.
- Restore the correct gateway and repeat both tests.
- Write a brief ticket: symptom, evidence, diagnosis, fix, verification. This is a simulated incident, not a real employer ticket.

## Design validation and limitations

The starter configurations were reviewed against the VLAN and IP addressing plan for matching access VLANs, trunk allowances, router tags and unique subnet/gateway assignments. They have not been executed in Packet Tracer or on physical equipment. The checklists are intentionally incomplete until the learner runs them.

Reference: [Cisco — Inter-VLAN routing with an external router](https://www.cisco.com/c/en/us/support/docs/lan-switching/inter-vlan-routing/14976-50.pdf). The lab uses a 2960 with fixed 802.1Q trunk encapsulation.
