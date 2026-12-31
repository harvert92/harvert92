# Infrastructure Support Lab

This beginner-friendly lab connects practical networking to the work of help desk, network administration and data center teams. It is a learning project, and the practice scenarios are invented. Complete the exercises and record your own observations before representing them as hands-on experience.

## Network topology for the exercises

```mermaid
flowchart TD
    W["Workstation<br/>192.0.2.20/24"] --- S[Access switch]
    S --- R["Gateway<br/>192.0.2.1"]
    R --- D[DNS resolver]
    R --- A[Application service]
```

The addresses are reserved for documentation and are used only as examples. The software never contacts them.

## Run the networking exercises

On Windows or macOS, open a terminal in this folder. Use Python 3.10 or later.

```sh
python network_lab.py --case healthy
python network_lab.py --case dns-failure
python network_lab.py --case gateway-mismatch
python network_lab.py --case link-down
python network_lab.py --case service-unreachable
python -m unittest -v
```

If your Mac uses the command `python3`, replace `python` with `python3`.

Each case prints its hypothetical network configuration, evidence, subnet calculation and a recommended investigation. A rule-based finding provides a lead. It cannot confirm the cause of a real incident.

## Real hands-on TCP exercise

```sh
python network_lab.py --loopback
```

Unlike the five practice cases, this command makes a real connection on your machine. It starts a small server on the loopback address (127.0.0.1) using an available port, connects a client, exchanges a short message and closes both sockets. It does not contact external devices or change system settings.

An OK reply verifies that the exchange worked locally. It does not prove that internet access or external services are working.

## Study sequence

| Exercise | Skill |
| --- | --- |
| Identify the network, mask and usable host range | IP addressing and subnetting |
| Compare gateway and DNS failures | Layer-by-layer troubleshooting |
| Complete the loopback exercise | TCP client/server basics |
| [Work a help desk practice ticket](help-desk.md) | Intake, triage, documentation and escalation |
| [Work a data center practice incident](data-center.md) | Asset identification, safe escalation and change control |
| [Record your own lab evidence](evidence-template.md) | Reproducible reporting and verification |

## Real-world system checks to practice on your own computer

Review local configuration without exposing private addresses, device names or MAC addresses in a public repository.

| Task | Windows PowerShell or CMD | macOS Terminal |
| --- | --- | --- |
| Inspect current interface configuration | `ipconfig /all` | `ifconfig` |
| Inspect the routing table | `route print` | `netstat -rn` |
| Review a DNS lookup | `nslookup localhost` | `nslookup localhost` |
| Verify local TCP/IP response | `ping 127.0.0.1` | `ping -c 4 127.0.0.1` |

DNS behavior can vary for localhost. The OS may resolve it locally even when an external DNS resolver cannot. A failed ping is also not sufficient proof that a host is down because ICMP may be filtered.

## Next milestones (planned)

- Help desk: complete three practice tickets, then compare the diagnosis with real local system checks.
- Network administration: build a small virtual network with two subnets, VLANs and a router; document the topology and test connectivity.
- Data center operations: create a mock rack inventory and maintenance/change checklist, then practice a link-down incident and escalation.
- Automation: add a read-only connectivity report and regression tests.

## What to demonstrate in an interview

Explain the difference between an IP address, subnet mask, default gateway, DNS and TCP port. Describe which evidence led to a possible cause, what check you would run next, and how you would confirm recovery.

## Validation

The unit tests check subnet arithmetic, invalid host/gateway values, finding priority and all five synthetic cases. All seven unit tests and five CLI scenarios passed in the Linux development environment. A real localhost TCP exchange also passed. Native Windows and macOS validation is still pending.
