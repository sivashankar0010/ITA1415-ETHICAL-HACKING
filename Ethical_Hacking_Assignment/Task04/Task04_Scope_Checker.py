
import ipaddress

IN_SCOPE = ["172.16.0.0/24", "10.10.5.0/25"]
EXCLUDED = ["172.16.0.128/26"]  # Production analyser network - never touch

def in_scope(ip):
    """Returns True only if ip is inside an in-scope block
    and outside every excluded block."""
    addr = ipaddress.ip_address(ip)

    # Check exclusions FIRST
    if any(addr in ipaddress.ip_network(net) for net in EXCLUDED):
        return False

    # Then check approved networks
    return any(addr in ipaddress.ip_network(net) for net in IN_SCOPE)


test_ips = [
    "172.16.0.10",
    "172.16.0.130",
    "172.16.0.200",
    "10.10.5.100",
    "10.10.5.200",
    "192.168.1.1",
    "172.16.0.1",
    "172.16.0.254",
    "10.10.5.1",
    "10.10.5.126"
]

for ip in test_ips:
    result = "IN SCOPE" if in_scope(ip) else "OUT OF SCOPE"
    print(f"{ip:15} {result}")
