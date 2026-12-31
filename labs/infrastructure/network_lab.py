"""Practice interpreting synthetic network evidence and experiment with loopback TCP."""
import argparse
import ipaddress
import json
import socket


CASES = {
    "healthy": {
        "ip": "192.0.2.20/24", "gateway": "192.0.2.1",
        "link": "up", "gateway_reachable": True,
        "dns_resolves": True, "tcp_service_reachable": True,
    },
    "dns-failure": {
        "ip": "192.0.2.20/24", "gateway": "192.0.2.1",
        "link": "up", "gateway_reachable": True,
        "dns_resolves": False, "tcp_service_reachable": True,
    },
    "gateway-mismatch": {
        "ip": "192.0.2.20/24", "gateway": "198.51.100.1",
        "link": "up", "gateway_reachable": False,
        "dns_resolves": False, "tcp_service_reachable": False,
    },
    "link-down": {
        "ip": "192.0.2.20/24", "gateway": "192.0.2.1",
        "link": "down", "gateway_reachable": False,
        "dns_resolves": False, "tcp_service_reachable": False,
    },
    "service-unreachable": {
        "ip": "192.0.2.20/24", "gateway": "192.0.2.1",
        "link": "up", "gateway_reachable": True,
        "dns_resolves": True, "tcp_service_reachable": False,
    },
}


def subnet_details(address, gateway):
    """Explain an IPv4 host address and test a typical on-link gateway."""
    interface = ipaddress.IPv4Interface(address)
    router = ipaddress.IPv4Address(gateway)
    network = interface.network
    # Conventional IPv4 LAN exercise. A /31 or /32 has different host semantics.
    if network.prefixlen > 30:
        raise ValueError("Use a conventional IPv4 LAN prefix between /0 and /30.")
    if interface.ip in (network.network_address, network.broadcast_address):
        raise ValueError("Host IP cannot be the network or broadcast address.")
    return {
        "network": str(network),
        "mask": str(network.netmask),
        "first_host": str(network.network_address + 1),
        "last_host": str(network.broadcast_address - 1),
        "usable_hosts": network.num_addresses - 2,
        "gateway_valid": (
            router in network
            and router != interface.ip
            and router not in (network.network_address, network.broadcast_address)
        ),
    }


def diagnose(case):
    """Return an investigation priority using the supplied practice evidence."""
    details = subnet_details(case["ip"], case["gateway"])
    if case["link"] == "down":
        finding = ("Link unavailable", "Check adapter status, cable and switch port. "
                   "Confirm the link returns before investigating upper layers.")
    elif not details["gateway_valid"]:
        finding = ("Gateway configuration mismatch", "Compare the gateway with the "
                   "assigned network and check DHCP or approved static settings.")
    elif not case["gateway_reachable"]:
        finding = ("Local gateway unreachable", "Check local addressing, VLAN assignment "
                   "and whether the gateway is configured to answer the test.")
    elif not case["dns_resolves"]:
        finding = ("Possible name resolution problem", "Compare name-based access with "
                   "IP-based access and verify the configured DNS resolver.")
    elif not case["tcp_service_reachable"]:
        finding = ("Service path needs investigation", "Check the intended service port, "
                   "server health and authorized firewall rules.")
    else:
        finding = ("Sample checks passed", "Confirm the affected application and "
                   "repeat checks if the reported problem remains.")
    return {"subnet": details, "finding": finding[0], "next_step": finding[1]}


def loopback_demo():
    """Use real TCP sockets on this computer only, without external networking."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind(("127.0.0.1", 0))
        server.listen(1)
        server.settimeout(3)
        port = server.getsockname()[1]
        with socket.create_connection(("127.0.0.1", port), timeout=3) as client:
            with server.accept()[0] as connection:
                connection.settimeout(3)
                client.sendall(b"HELLO")
                # Read until the complete small message arrives.
                received = b""
                while len(received) < 5:
                    chunk = connection.recv(5 - len(received))
                    if not chunk:
                        raise ConnectionError("Client closed before sending the full message.")
                    received += chunk
                connection.sendall(b"OK" if received == b"HELLO" else b"NO")
                reply = b""
                while len(reply) < 2:
                    chunk = client.recv(2 - len(reply))
                    if not chunk:
                        raise ConnectionError("Server closed before replying.")
                    reply += chunk
    return {"address": "127.0.0.1", "port": port,
            "received": reply.decode("ascii"), "passed": reply == b"OK"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group(required=True)
    actions.add_argument("--case", choices=CASES, help="Use invented network evidence.")
    actions.add_argument("--loopback", action="store_true", help="Run a real local TCP exchange.")
    args = parser.parse_args()

    try:
        if args.loopback:
            report = {"mode": "Real loopback TCP exchange", **loopback_demo()}
        else:
            case = CASES[args.case]
            report = {"mode": "Synthetic training case", "case": args.case,
                      "evidence": case, **diagnose(case)}
    except (ValueError, OSError) as error:
        parser.exit(1, f"Lab could not complete: {error}\n")
    print(json.dumps(report, indent=2))
    if args.loopback and not report["passed"]:
        parser.exit(1, "Loopback exchange did not pass.\n")


if __name__ == "__main__":
    main()
