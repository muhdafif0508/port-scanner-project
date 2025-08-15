import socket
import re
from common_port import ports_and_services

def get_open_ports(target, port_range, verbose=False):
    open_ports = []

    # Check if target is IP address format
    ip_pattern = re.compile(r"^\d{1,3}(\.\d{1,3}){3}$")
    is_ip = bool(ip_pattern.match(target))

    # Validate and resolve target
    if is_ip:
        # Check each octet range (0–255)
        try:
            if not all(0 <= int(o) <= 255 for o in target.split(".")):
                return "Error: Invalid IP address"
            ip = target
            try:
                host = socket.gethostbyaddr(ip)[0]
            except socket.herror:
                host = None
        except ValueError:
            return "Error: Invalid IP address"
    else:
        try:
            ip = socket.gethostbyname(target)
            host = target
        except socket.gaierror:
            return "Error: Invalid hostname"

    # Scan the given range
    for port in range(port_range[0], port_range[1] + 1):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            if sock.connect_ex((ip, port)) == 0:
                open_ports.append(port)
            sock.close()
        except Exception:
            pass

    # Return list if not verbose
    if not verbose:
        return open_ports

    # Verbose output
    name_to_display = host if host else ip
    result = f"Open ports for {name_to_display} ({ip})\nPORT     SERVICE\n"
    for port in open_ports:
        service = ports_and_services.get(port, "unknown")
        result += f"{port:<9}{service}\n"
    return result.strip()
