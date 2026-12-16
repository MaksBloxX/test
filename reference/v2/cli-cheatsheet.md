Language: **বাংলা (Default)** | [Switch to English](cli-cheatsheet.en.md)

# Networking CLI Cheat Sheet

[কোর্স সূচি](../../course/README.md) · [প্রধান পাতা](../../README.md)

কমান্ডের আগে device ও privilege mode যাচাই করুন। IOS model/version ও Packet Tracer সংস্করণভেদে syntax বা সমর্থন ভিন্ন হতে পারে; configuration পরিবর্তন শুধু অনুমোদিত lab-এ করুন।

| কাজ | Device / command | অর্থ ও সতর্কতা |
| --- | --- | --- |
| IP ও interface | Router/L3 switch: `show ip interface brief` | IP, interface status ও line protocol দেখায়। |
| Route | Router/L3 switch: `show ip route` | Connected, static ও learned IPv4 route দেখায়। |
| IPv6 route | Router/L3 switch: `show ipv6 route` | IPv6 routing table দেখায়। |
| Configuration | Router/switch: `show running-config` | বর্তমান config; সংবেদনশীল তথ্য থাকতে পারে। |
| Save | Privileged EXEC: `copy running-config startup-config` | পুনরায় চালুর জন্য running config save; prompt এ filename নিশ্চিত করুন। |
| VLAN | Switch: `show vlan brief` | VLAN ও access port তালিকা। |
| Trunk | Switch: `show interfaces trunk` | Trunk, allowed ও forwarding VLAN দেখুন। |
| STP | Switch: `show spanning-tree` | Root, role ও port state দেখুন। |
| EtherChannel | Switch: `show etherchannel summary` | Bundle ও member state যাচাই। |
| DHCP | DHCP router: `show ip dhcp binding` | DHCP lease; snooping binding ভিন্ন table। |
| Snooping | Switch: `show ip dhcp snooping binding` | Snooping database; simulator সীমাবদ্ধতা সম্ভব। |
| OSPF | Router: `show ip ospf neighbor` | প্রতিবেশী ও adjacency state। |
| HSRP | Router/L3 switch: `show standby brief` | Active, standby ও virtual IP। |
| ACL | Router: `show access-lists` | ACL entry ও match counter। |
| NAT | Router: `show ip nat translations` | বর্তমান translation; traffic তৈরি করে দেখুন। |
| SSH | Router: `show ip ssh` | SSH server/version অবস্থা। |
| PC IP | PC command prompt: `ipconfig` | IP, mask ও gateway; বিস্তারিতের জন্য `ipconfig /all` যেখানে সমর্থিত। |
| Reachability | PC/router: `ping <address>` | ICMP test; failure মানেই application বা link down নয়। |
| Path | PC: `tracert <address>` | Hop-এর ইঙ্গিত; filtered hop নাও দেখাতে পারে। |

## নিরাপদ config pattern

```text
enable
configure terminal
interface gigabitEthernet 0/0
! Address ও mask নিজের plan অনুযায়ী দিন
ip address 192.168.1.1 255.255.255.0
no shutdown
end
show ip interface brief
```

এটি বিচ্ছিন্ন router lab-এর উদাহরণ; অন্য interface বা production-এ অন্ধভাবে চালাবেন না। সম্পূর্ণ lab ও troubleshooting-এর জন্য সংশ্লিষ্ট কোর্স অধ্যায় ব্যবহার করুন।
