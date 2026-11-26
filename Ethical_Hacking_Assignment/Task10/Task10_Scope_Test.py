
import ipaddress

IN_SCOPE = [
    "172.16.0.0/24",
    "10.10.5.0/25"
]

EXCLUDED = [
    "172.16.0.128/26"
]

def in_scope(ip):
    addr = ipaddress.ip_address(ip)

    if any(addr in ipaddress.ip_network(net) for net in EXCLUDED):
        return False

    return any(addr in ipaddress.ip_network(net) for net in IN_SCOPE)


test_ips = [
    "172.16.0.10",
    "172.16.0.50",
    "172.16.0.100",
    "172.16.0.127",
    "172.16.0.128",
    "172.16.0.130",
    "172.16.0.150",
    "172.16.0.190",
    "172.16.0.200",
    "172.16.0.254",
    "10.10.5.1",
    "10.10.5.25",
    "10.10.5.64",
    "10.10.5.100",
    "10.10.5.126",
    "10.10.5.127",
    "10.10.5.128",
    "10.10.5.200",
    "192.168.1.1",
    "8.8.8.8"
]

print("TASK 10 - SCOPE CHECKER TEST")
print("-" * 45)

for ip in test_ips:
    result = "IN SCOPE" if in_scope(ip) else "OUT OF SCOPE"
    print(f"{ip:16} {result}")

print("-" * 45)
print("Total IP addresses tested:", len(test_ips))
