import port_scanner

target = input("Enter IP address or hostname: ")
start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))
verbose = input("Verbose output? (y/n): ").lower() == "y"

print(port_scanner.get_open_ports(target, [start_port, end_port], verbose))
