print("=== Simple Network Host Calculator ===")
prefix = int(input("Enter CIDR prefix (e.g., 24): "))
hosts = (2 ** (32 - prefix)) - 2
print(f"Usable IP addresses: {hosts}")
