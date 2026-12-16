Language: [বাংলায় পড়ুন](cli-cheatsheet.md) | **English**

# Networking CLI Cheat Sheet

[Course index](../../en/course/README.md) · [Home](../../README.en.md)

Check device and privilege mode before using commands. Syntax and support vary by IOS model/version and Packet Tracer release; change configuration only in an authorized lab.

| Task | Device / command | Meaning and caution |
| --- | --- | --- |
| IP and interfaces | Router/L3 switch: `show ip interface brief` | Shows IP, interface status and line protocol. |
| Routes | Router/L3 switch: `show ip route` | Displays connected, static and learned IPv4 routes. |
| IPv6 routes | Router/L3 switch: `show ipv6 route` | Shows the IPv6 routing table. |
| Configuration | Router/switch: `show running-config` | Current configuration; it may contain sensitive data. |
| Save | Privileged EXEC: `copy running-config startup-config` | Saves running configuration for reboot; confirm filename at prompt. |
| VLANs | Switch: `show vlan brief` | Lists VLANs and access ports. |
| Trunks | Switch: `show interfaces trunk` | Inspect trunk, allowed and forwarding VLANs. |
| STP | Switch: `show spanning-tree` | Inspect root, roles and port states. |
| EtherChannel | Switch: `show etherchannel summary` | Check bundle and member status. |
| DHCP | DHCP router: `show ip dhcp binding` | DHCP leases; snooping bindings are a different table. |
| Snooping | Switch: `show ip dhcp snooping binding` | Snooping database; simulator limitations may apply. |
| OSPF | Router: `show ip ospf neighbor` | Neighbor and adjacency states. |
| HSRP | Router/L3 switch: `show standby brief` | Active, standby and virtual IP. |
| ACL | Router: `show access-lists` | ACL entries and match counters. |
| NAT | Router: `show ip nat translations` | Current translations; generate traffic to inspect them. |
| SSH | Router: `show ip ssh` | SSH server/version status. |
| PC IP | PC command prompt: `ipconfig` | IP, mask and gateway; use `ipconfig /all` for details where supported. |
| Reachability | PC/router: `ping <address>` | ICMP test; failure does not by itself prove an application or link is down. |
| Path | PC: `tracert <address>` | Hop clues; filtered hops may not appear. |

## Safe configuration pattern

```text
enable
configure terminal
interface gigabitEthernet 0/0
! Use the address and mask from your own plan
ip address 192.168.1.1 255.255.255.0
no shutdown
end
show ip interface brief
```

This is an isolated router lab example; do not run it blindly on another interface or in production. Use the relevant course lesson for complete labs and troubleshooting.
