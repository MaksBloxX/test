Language: **বাংলা (Default)** | [Switch to English](../../en/course/05-routing-redundancy-ipv6/17-static-default-routing.md)

# ১৭. Static ও Default Routing

**মডিউল:** ০৫ — Routing, Redundancy ও IPv6  
**সময়:** প্রায় ৯০ মিনিট  
**পূর্বশর্ত:** [IPv4 Addressing](../02-ipv4-subnetting/05-ipv4-addressing.md), [Router CLI](../03-cli-core-services/08-router-cli-basics.md)  
**ল্যাব ফাইল:** [Static routing `.pkt`](../../pkt-files/labs/lesson-02-static-routing.pkt); প্রস্তুত ফাইলের port/IP নিচের নিজে তৈরি lab থেকে ভিন্ন হতে পারে।

## শেখার লক্ষ্য

- Connected, static ও default route-এর ভূমিকা ব্যাখ্যা করা।
- Next hop ও longest-prefix match বুঝতে পারা।
- দুই router-এ যাওয়া ও ফেরার route configure করা।
- Routing table, interface ও end-to-end ping যাচাই করা।

## ১. Router কীভাবে পথ বেছে নেয়?

Router packet-এর destination IP দেখে routing table থেকে উপযুক্ত route বেছে নেয়। Interface-এ বৈধ IP ও active link থাকলে সংশ্লিষ্ট network সাধারণত **connected route** হিসেবে table-এ আসে। **Static route** administrator নির্দিষ্ট destination prefix ও next hop দিয়ে configure করে। Dynamic routing-এ router protocol দিয়ে পথ শিখতে পারে; সেটি পরবর্তী অধ্যায়ে।

একাধিক matching route থাকলে সাধারণত সবচেয়ে নির্দিষ্ট prefix—**longest-prefix match**—ব্যবহৃত হয়। `0.0.0.0/0` হলো IPv4 default route: আর কোনো বেশি নির্দিষ্ট route না মিললে সেটি ব্যবহার করা যায়। Default route থাকলেই internet পৌঁছানো যাবে না; পরবর্তী পথ, return route ও প্রয়োজনীয় policy/NAT-ও সঠিক হতে হবে।

```text
Destination 192.168.20.10
      |
      +-- 192.168.20.0/24 মেলে? --> হ্যাঁ: বেশি নির্দিষ্ট route
      `-- না হলে 0.0.0.0/0 থাকলে --> default next hop
```

Next-hop IP হলো পরবর্তী router-এর reachable interface, চূড়ান্ত host নয়। একদিকে route থাকলেই যথেষ্ট নয়; response ফেরার পথও লাগবে।

## ২. Lab topology ও address plan

দুটি Cisco 1941 router, দুটি switch ও দুটি PC নিন। প্রতিটি router-এর G0/0 নিজস্ব LAN switch-এ এবং G0/1 অন্য router-এর G0/1-এ যুক্ত করুন। Ethernet cable নির্বাচন ও interface নাম আপনার Packet Tracer model অনুযায়ী মিলিয়ে নিন।

```text
PC-A .10 -- SW1 -- .1 G0/0 [R1] G0/1 .1 === .2 G0/1 [R2] G0/0 .1 -- SW2 -- PC-B .10
     192.168.10.0/24                  10.0.0.0/30                   192.168.20.0/24
```

| Device | Interface | Address / mask | Gateway |
| --- | --- | --- | --- |
| PC-A | FastEthernet0 | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| R1 | G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| R1 | G0/1 | `10.0.0.1 / 255.255.255.252` | — |
| R2 | G0/1 | `10.0.0.2 / 255.255.255.252` | — |
| R2 | G0/0 | `192.168.20.1 / 255.255.255.0` | — |
| PC-B | FastEthernet0 | `192.168.20.10 / 255.255.255.0` | `192.168.20.1` |

`10.0.0.0/30`-এর সাধারণ usable address `.1` ও `.2`। এই lab-এ R1-এ R2 LAN-এর নির্দিষ্ট static route এবং R2-এ R1-এর দিকে default route দেব। এটি শুধু routing শেখার উদাহরণ; R1-এর কাছে অজানা destination-এর পরবর্তী পথ নেই।

## ৩. R1 ও R2 configure করুন

PC দুটিতে **Desktop → IP Configuration**-এ table-এর address, mask ও gateway দিন। Router CLI-তে initial dialog এলে `no` দিন। R1-এর user EXEC থেকে:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
no shutdown
exit
interface gigabitEthernet 0/1
ip address 10.0.0.1 255.255.255.252
no shutdown
exit
ip route 192.168.20.0 255.255.255.0 10.0.0.2
end
copy running-config startup-config
```

R2-এর user EXEC থেকে:

```text
enable
configure terminal
hostname R2
interface gigabitEthernet 0/0
ip address 192.168.20.1 255.255.255.0
no shutdown
exit
interface gigabitEthernet 0/1
ip address 10.0.0.2 255.255.255.252
no shutdown
exit
ip route 0.0.0.0 0.0.0.0 10.0.0.1
end
copy running-config startup-config
```

Save prompt এলে default filename গ্রহণ করুন। `ip route`-এর প্রথম address destination network, দ্বিতীয়টি mask এবং শেষটি next-hop IP। R1-এর static route কেবল `192.168.20.0/24`-এর জন্য; R2-এর default route অন্য কোনো বেশি নির্দিষ্ট route না মেলা destination-কে R1-এর দিকে পাঠায়। Real network-এ default route-এর প্রভাব ও loop-এর সম্ভাবনা বুঝে অনুমতি নিয়ে configuration পরিবর্তন করুন।

## ৪. যাচাই ও packet flow

প্রতিটি router-এর privileged EXEC-এ:

```text
show ip interface brief
show ip route
show running-config
```

দুই interface `up/up` ও সরাসরি connected network-গুলো দেখুন। R1-এ `192.168.20.0/24` static route এবং R2-এ default route `10.0.0.1`-এর দিকে দেখুন; IOS output-এ static route সাধারণত `S` এবং default route `S*` হিসেবে চিহ্নিত হতে পারে। Exact output model/version অনুযায়ী বদলায়।

R1 থেকে `ping 10.0.0.2`; PC-A থেকে `ping 192.168.10.1`, `ping 10.0.0.2` এবং `ping 192.168.20.10` চালান। PC-B থেকেও `ping 192.168.10.10` করুন। প্রথম packet ARP-এর জন্য timeout হতে পারে; আবার চেষ্টা করুন।

PC-A remote destination চিনে gateway R1-এ পাঠায়। R1 তার static route দিয়ে R2-কে next hop হিসেবে ব্যবহার করে; R2 connected LAN-এ PC-B-কে পৌঁছে দেয়। PC-B-এর reply R2 gateway দিয়ে ফেরে; R2-এর default route R1-এ পৌঁছে দেয় এবং R1 তার connected LAN-এ forward করে।

## ৫. সমস্যা সমাধান

- **Interface down:** port/cable, অন্য endpoint ও `no shutdown` দেখুন।
- **Router-to-router ping ব্যর্থ:** উভয় G0/1 address, `/30` mask ও link state পরীক্ষা করুন।
- **Router ping চলে, end-to-end ব্যর্থ:** PC IP/mask/gateway, R1-এর destination route ও R2-এর return/default route দেখুন।
- **Route table-এ নেই:** সঠিক mode-এ command, next-hop reachability ও interface status যাচাই করুন; model/version অনুযায়ী output ভিন্ন হতে পারে।
- **নির্দিষ্ট route/default ভুল পথে যায়:** `show ip route` দিয়ে সবচেয়ে নির্দিষ্ট matching prefix ও next hop পরীক্ষা করুন। Simulator-এ ফল নিজে পরীক্ষা করুন।

## ৬. কুইজ

<details><summary>১. Static route কে নির্ধারণ করে?</summary>

Administrator destination prefix ও next hop বা উপযুক্ত exit interface configure করেন।
</details>
<details><summary>২. IPv4 default route-এর prefix কী?</summary>

`0.0.0.0/0`।
</details>
<details><summary>৩. /24 ও /0 দুটিই destination-এর সঙ্গে মিললে কোনটি বেশি নির্দিষ্ট?</summary>

`/24`; longest-prefix match-এ এটি `/0`-এর চেয়ে বেশি নির্দিষ্ট।
</details>
<details><summary>৪. দুই দিকের route কেন জরুরি?</summary>

Request পৌঁছালেও reply ফেরার উপযুক্ত পথ না থাকলে end-to-end যোগাযোগ ব্যর্থ হয়।
</details>
<details><summary>৫. Default route থাকলেই কি internet চলবে?</summary>

না; পরবর্তী পথ, return route ও প্রয়োজনীয় policy/NAT-সহ অন্য শর্তও সঠিক হতে হবে।
</details>

[← আগের অধ্যায়](../04-switching-l2-security/16-dhcp-snooping-dai.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](18-dynamic-routing-ospf.md)
