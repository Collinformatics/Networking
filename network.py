#!/bin/python

import argparse, ipaddress
from colorama import Fore, Back, Style, init

"""
	Evaluate how a network is configured, and it's range of usable host addresses
	
	Two inputs are required:
	- An IP address
	- Netmask as an octet, or CIDR notation
"""

# Colors
c1 = Fore.LIGHTMAGENTA_EX
c2 = Fore.LIGHTCYAN_EX
c3 = Fore.RED
rst = Style.RESET_ALL

parser = argparse.ArgumentParser(description='Network Configuration')
parser.add_argument('-a', '--address', help='IP address', required=True)
parser.add_argument('-n', '--netmask', help='Netmask in octet, ex: 255.255.255.0', default='')
parser.add_argument('-c', '--cidr', help='Netmask in CIDR notation, ex: /24', default=24)

args = parser.parse_args()

netmask = args.netmask
if netmask:
	cidr = sum(bin(int(octet)).count('1') for octet in netmask.split('.'))
else:
	cidr = args.cidr.replace('/','')
ip = ipaddress.IPv4Address(args.address)
network = ipaddress.IPv4Network(f"{ip}/{cidr}", strict=False)

print(f'IP Address:        {c1}{ip}{rst}/{c1}{cidr}{rst}')
if netmask:
	print(f'Netmask:           {c1}{netmask}{rst}')
print(f"Network Address:   {c2}{network.network_address}{rst}")
print(f"Broadcast Address: {c2}{network.broadcast_address}{rst}")
print(f"Usable Host Range: {c3}{network.network_address + 1}{rst}-{c3}{network.broadcast_address - 1}{rst}")

