import socket
dns_file = "{subdomains_file}"
ip_file = "{OUtput_file_name}"
with open(dns_file,"r") as file:
	domains = file.read().splitlines()
with open(ip_file, "w") as out:
	for domain in domains:
		try:
			ips = socket.gethostbyname_ex(domain)[2]
			for ip in ips:
				out.write(f"{ip}\n")
				print(f"{domain} -> {ip}\n")
		except socket.gaierror:
			out.write(f"{domain} -> NOT resolved\n")
			print(f"{domain} -> NOT resolved")
print("\n all ips saved in resoved_ips.txt")

