Language: **বাংলা (Default)** | [Switch to English](../../en/course/05-routing-redundancy-ipv6/18-dynamic-routing-ospf.md)

# ১৮. Dynamic Routing: RIPv2 ও Single-Area OSPF

**মডিউল:** ০৫ — Routing, Redundancy ও IPv6  
**সময়:** প্রায় ১২০ মিনিট  
**পূর্বশর্ত:** [Static ও Default Routing](17-static-default-routing.md), [Subnetting](../02-ipv4-subnetting/06-subnetting-basics.md)  
**ল্যাব ফাইল:** নতুন `.pkt` দেওয়া নেই; topology নিজে তৈরি করুন। তিন-router redundant topology ও failover-এর অতিরিক্ত ধাপ [মূল practical guide](../../lessons/13-dynamic-routing-ospf.md)-এ আছে।

## শেখার লক্ষ্য

- Static ও dynamic routing-এর পার্থক্য ও convergence ব্যাখ্যা করা।
- RIPv2 ও OSPF-এর মৌলিক পার্থক্য বোঝা।
- দুটি router-এ RIPv2 ও single-area OSPF পৃথকভাবে configure করা।
- Neighbor, routing table ও দুই দিকের reachability যাচাই করা।
- Failover পরীক্ষার জন্য বিকল্প পথের প্রয়োজন বুঝতে পারা।

## ১. Dynamic routing কী?

Static route administrator নিজে নির্ধারণ করেন। Dynamic routing protocol ব্যবহার করে router প্রতিবেশীর সঙ্গে routing তথ্য বিনিময় করে এবং topology পরিবর্তনের পর নতুন পথ হিসাব করতে পারে। নতুন পরিস্থিতিতে router-গুলোর table স্থিতিশীল হতে যে সময় লাগে তাকে **convergence** বলে। Dynamic routing স্বয়ংক্রিয় হলেও ভুল interface, address বা policy ঠিক করে দেয় না।

**RIPv2** একটি distance-vector protocol; hop count metric হিসেবে ব্যবহার করে, সর্বোচ্চ গ্রহণযোগ্য metric ১৫ এবং ১৬ unreachable বোঝায়। **OSPFv2** একটি link-state protocol; area-র topology তথ্য ব্যবহার করে এবং পথের cost বিবেচনা করে। এই lab IPv4-এর OSPFv2, IPv6 OSPFv3 নয়। দুটিই CIDR/subnet mask সমর্থন করে; model ও IOS capability অনুযায়ী আচরণ যাচাই করুন।

## ২. Common topology

দুটি 1941 router, দুটি switch ও দুটি PC নিন। PC-A → SW1 → R1 G0/0; R1 G0/1 → R2 G0/1; R2 G0/0 → SW2 → PC-B। Packet Tracer model অনুযায়ী interface ও Ethernet cable নির্বাচন করুন।

```text
PC-A .10 -- SW1 -- .1 [R1] .1 === .2 [R2] .1 -- SW2 -- PC-B .10
  192.168.10.0/24        10.0.0.0/30          192.168.20.0/24
```

| Device | Interface | IPv4 / mask | Gateway |
| --- | --- | --- | --- |
| PC-A | Fa0 | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| R1 | G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| R1 | G0/1 | `10.0.0.1 / 255.255.255.252` | — |
| R2 | G0/1 | `10.0.0.2 / 255.255.255.252` | — |
| R2 | G0/0 | `192.168.20.1 / 255.255.255.0` | — |
| PC-B | Fa0 | `192.168.20.10 / 255.255.255.0` | `192.168.20.1` |

PC-তে **Desktop → IP Configuration**-এ table অনুযায়ী address দিন। Router-এর initial dialog এলে `no` দিন। নিচের base configuration দুটি lab-এর জন্য একই; RIPv2 ও OSPF **আলাদা simulator copy-তে** চালান। পূর্বের static/default route এই lab-এ যোগ করবেন না।

### R1: base configuration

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
end
```

### R2: base configuration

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
end
```

দুই router-এ `show ip interface brief` দিয়ে interface `up/up` যাচাই করুন; R1 থেকে `ping 10.0.0.2` চালান। PC gateway ও cable ঠিক না হলে protocol configure করার আগে সেগুলো ঠিক করুন।

## ৩. Lab A: RIPv2

Base configuration-এর একটি copy ব্যবহার করুন। PC-facing LAN-এ neighbor router না থাকায় সেটি passive করা হয়েছে: LAN advertise হয়, কিন্তু ওই interface-এ RIP update পাঠানো হয় না।

**R1:**

```text
configure terminal
router rip
version 2
no auto-summary
network 192.168.10.0
network 10.0.0.0
passive-interface gigabitEthernet 0/0
end
```

**R2:**

```text
configure terminal
router rip
version 2
no auto-summary
network 192.168.20.0
network 10.0.0.0
passive-interface gigabitEthernet 0/0
end
```

RIP-এর IOS `network` command উপযুক্ত interface সক্রিয় করে; এখানে `10.0.0.0` major network, WAN-এর `/30` mask আলাদাভাবে interface-এ দেওয়া আছে। `no auto-summary` classful automatic summarization বন্ধ করে।

উভয় router-এ `show ip protocols` ও `show ip route` চালান। Convergence-এর পর R1-এ `192.168.20.0/24` এবং R2-এ `192.168.10.0/24` RIP থেকে শেখা route সাধারণত `R` চিহ্নে দেখা প্রত্যাশিত। PC-A থেকে `ping 192.168.20.10` এবং PC-B থেকে `ping 192.168.10.10` চালান। প্রথম packet ARP-এর জন্য timeout হতে পারে।

## ৪. Lab B: Single-area OSPFv2

**নতুন base topology copy** ব্যবহার করুন; Lab A-এর RIP বা আগের static route এখানে রাখবেন না। OSPF wildcard mask-এ subnet mask-এর bit উল্টানো হয়: `/24` mask `255.255.255.0`-এর wildcard `0.0.0.255`, আর `/30` mask `255.255.255.252`-এর wildcard `0.0.0.3`। IOS OSPF `network` statement interface address মেলায়; সেটি interface-এর subnet mask পরিবর্তন করে না।

**R1:**

```text
configure terminal
router ospf 1
router-id 1.1.1.1
network 192.168.10.0 0.0.0.255 area 0
network 10.0.0.0 0.0.0.3 area 0
passive-interface gigabitEthernet 0/0
end
```

**R2:**

```text
configure terminal
router ospf 1
router-id 2.2.2.2
network 192.168.20.0 0.0.0.255 area 0
network 10.0.0.0 0.0.0.3 area 0
passive-interface gigabitEthernet 0/0
end
```

`1` স্থানীয় OSPF process ID; এটি অন্য router-এর process ID-এর সঙ্গে এক হতে বাধ্য নয়। Router ID প্রতিটি router-এ অনন্য রাখুন। `area 0` উভয় transit interface-এ একই; LAN interface passive হলেও subnet advertise হতে পারে। আগে OSPF চলমান topology-তে router ID বদলালে process restart লাগতে পারে—বাস্তব device-এ অনুমতি ও প্রভাব যাচাই ছাড়া restart করবেন না।

### OSPF যাচাই

উভয় router-এ privileged EXEC-এ:

```text
show ip interface brief
show ip ospf neighbor
show ip ospf interface brief
show ip route
show ip protocols
```

Transit interface up এবং দুই router-এর neighbor সম্পর্কের state `FULL` প্রত্যাশিত। R1-এ remote `192.168.20.0/24` ও R2-এ `192.168.10.0/24` সাধারণত `O` route হিসেবে দেখা উচিত। PC-দুটির মধ্যে উভয় দিকে ping করুন। Exact output ও convergence time model/version অনুযায়ী বদলায়।

### বিকল্প পথ ও failover

উপরের দুই-router topology-তে transit link একটিই: link বন্ধ হলে কোনো বিকল্প পথ নেই। Dynamic routing মানেই বিকল্প link নিজে তৈরি হয় না। [তিন-router মূল lab](../../lessons/13-dynamic-routing-ospf.md)-এর redundant topology-তে address ও OSPF adjacency তৈরি করে আগে তিন router-এর route দেখুন, তারপর একটি link বন্ধ করে convergence-এর পরে route ও ping আবার পরীক্ষা করুন। Simulator-এ নিজে না পরীক্ষা করা পর্যন্ত failover সফল দাবি করবেন না।

## Extended lab: তিন-router redundant triangle

এটি উপরের দুই-router lab থেকে **আলাদা project**। তিনটি 2911 router (প্রতিটিতে তিনটি Gigabit port), তিনটি switch ও তিনটি PC দিয়ে [মূল redundant scenario](../../lessons/13-dynamic-routing-ospf.md) তৈরি করুন। Router-to-router link তিনটি আলাদা cable; model/port ও cable type যাচাই করুন। প্রস্তুত `.pkt` দাবি করা হচ্ছে না।

```text
                         R3 -- SW3 -- PC3 192.168.3.10/24
                        /  \
           10.0.23.0/30    10.0.13.0/30
                      /      \
 PC2 -- SW2 -- R2 ======== R1 -- SW1 -- PC1
 192.168.2.10  10.0.12.0/30          192.168.1.10
```

| Router | G0/0 LAN / gateway | G0/1 | G0/2 |
| --- | --- | --- | --- |
| R1 | `192.168.1.1/24` | `10.0.12.1/30` → R2 G0/1 | `10.0.13.1/30` → R3 G0/2 |
| R2 | `192.168.2.1/24` | `10.0.12.2/30` → R1 G0/1 | `10.0.23.1/30` → R3 G0/1 |
| R3 | `192.168.3.1/24` | `10.0.23.2/30` → R2 G0/2 | `10.0.13.2/30` → R1 G0/2 |

PC1/PC2/PC3 যথাক্রমে `192.168.1.10/24`, `192.168.2.10/24`, `192.168.3.10/24`; gateway নিজ নিজ router-এর LAN `.1`। PC-তে **Desktop → IP Configuration → Static** ব্যবহার করুন। প্রতিটি নিচের block **শুধু নির্দেশিত router**-এ চালান; তিনটি protocol configuration area 0, LAN interface passive।

**R1:**

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.1.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 10.0.12.1 255.255.255.252
 no shutdown
 exit
interface gigabitEthernet 0/2
 ip address 10.0.13.1 255.255.255.252
 no shutdown
 exit
router ospf 1
 router-id 1.1.1.1
 passive-interface gigabitEthernet 0/0
 network 192.168.1.0 0.0.0.255 area 0
 network 10.0.12.0 0.0.0.3 area 0
 network 10.0.13.0 0.0.0.3 area 0
end
```

**R2:**

```text
enable
configure terminal
hostname R2
interface gigabitEthernet 0/0
 ip address 192.168.2.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 10.0.12.2 255.255.255.252
 no shutdown
 exit
interface gigabitEthernet 0/2
 ip address 10.0.23.1 255.255.255.252
 no shutdown
 exit
router ospf 1
 router-id 2.2.2.2
 passive-interface gigabitEthernet 0/0
 network 192.168.2.0 0.0.0.255 area 0
 network 10.0.12.0 0.0.0.3 area 0
 network 10.0.23.0 0.0.0.3 area 0
end
```

**R3:**

```text
enable
configure terminal
hostname R3
interface gigabitEthernet 0/0
 ip address 192.168.3.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 10.0.23.2 255.255.255.252
 no shutdown
 exit
interface gigabitEthernet 0/2
 ip address 10.0.13.2 255.255.255.252
 no shutdown
 exit
router ospf 1
 router-id 3.3.3.3
 passive-interface gigabitEthernet 0/0
 network 192.168.3.0 0.0.0.255 area 0
 network 10.0.23.0 0.0.0.3 area 0
 network 10.0.13.0 0.0.0.3 area 0
end
```

`0.0.0.255` হলো `/24` এবং `0.0.0.3` হলো `/30`-এর wildcard। OSPF network statement interface match করে প্রক্রিয়ায় অংশগ্রহণ করায়; passive LAN advertise হয় কিন্তু সেখানে neighbor hello পাঠানো হয় না। নতুন lab-এ স্বতন্ত্র router ID প্রক্রিয়া শুরুতে দিন; চালু process-এর ID পরিবর্তনে restart লাগতে পারে, যা শুধু অনুমোদিত lab-এ বিবেচনা করুন।

প্রতিটি router-এ `show ip interface brief`, `show ip ospf neighbor`, `show ip route` দেখুন। প্রতিটি point-to-point Ethernet segment-এ প্রতিবেশীর সঙ্গে FULL adjacency ও remote LAN-এর `O` route প্রত্যাশিত; PC1 ↔ PC2 ও PC1 ↔ PC3 ping দুই দিকেই যাচাই করুন। OSPF convergence-এর আগে অপেক্ষা ও প্রথম ARP timeout হলে retry করুন। অন্য static route যেন এই test আড়াল না করে তা দেখুন।

**Failover test:** শুধু এই isolated project-এর একটি saved copy-তে R1–R2 link বিচ্ছিন্ন করুন। Convergence-এর পর R1 ও R2-তে neighbor ও route পুনরায় দেখুন, PC1 ↔ PC2 ping পুনরায় করুন; বিকল্প R1 → R3 → R2 path প্রত্যাশিত। Link ফেরত দিয়ে state ও ping আবার পরীক্ষা করুন। Baseline ও পরে actual next hop, interface এবং সময় রেকর্ড করুন; খালি diagram নয়, প্রকৃত route table প্রমাণ। Neighbor না এলে WAN up/up, দুপাশের `/30`, area, router ID, passive status ও hello/timer/model support যাচাই করুন। একই topology-তে RIP পরীক্ষা করলে আলাদা copy নিন; RIP ও OSPF একসঙ্গে চালিয়ে protocol ফল গুলিয়ে ফেলবেন না। Packet Tracer-এ এই lab এখানে চালানো হয়নি।

## ৫. সমস্যা সমাধান

- **Neighbor নেই:** interface up/up, একই link-এর IP/mask, OSPF network statement, area এবং transit interface ভুল করে passive কি না দেখুন।
- **Neighbor আছে, route নেই:** remote LAN interface up, সঠিক network statement, `show ip protocols` ও `show ip route` পরীক্ষা করুন।
- **PC ping ব্যর্থ:** উভয় PC-র address/mask/gateway, দুই দিকের route ও ACL থাকলে policy দেখুন।
- **ভুল protocol-এর route দেখা যায়:** পৃথক lab copy-তে RIP, OSPF ও static route মিশে গেছে কি না পরীক্ষা করুন।
- Configuration ধরে রাখতে পরীক্ষার পর সংশ্লিষ্ট router-এ `copy running-config startup-config` দিন; production-এ পরিবর্তনের অনুমতি নিন।

## ৬. কুইজ

<details><summary>১. Convergence কী?</summary>

Topology পরিবর্তনের পর routing তথ্য নতুন স্থিতিশীল অবস্থায় পৌঁছানোর প্রক্রিয়া ও সময়।
</details>
<details><summary>২. RIPv2 কোন metric ব্যবহার করে?</summary>

Hop count; ১৬ unreachable বোঝায়।
</details>
<details><summary>৩. /30-এর wildcard mask কী?</summary>

`0.0.0.3`।
</details>
<details><summary>৪. OSPF neighbor দেখার command কী?</summary>

`show ip ospf neighbor`।
</details>
<details><summary>৫. একটি মাত্র link নষ্ট হলে এই দুই-router lab-এ OSPF কি নতুন পথ তৈরি করবে?</summary>

না; বিকল্প physical/logical path না থাকলে অন্য route নির্বাচন করার পথ নেই।
</details>

[← আগের অধ্যায়](17-static-default-routing.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](19-hsrp-gateway-redundancy.md)
