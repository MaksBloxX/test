Language: **বাংলা (Default)** | [Switch to English](../../en/course/05-routing-redundancy-ipv6/20-ipv6-slaac-routing.md)

# ২০. IPv6, SLAAC ও Routing

**মডিউল:** ০৫ — Routing, Redundancy ও IPv6  
**সময়:** প্রায় ১২০ মিনিট  
**পূর্বশর্ত:** [Static Routing](17-static-default-routing.md), [OSPF](18-dynamic-routing-ospf.md)  
**ল্যাব ফাইল:** নতুন `.pkt` নেই; নিচের topology নিজে তৈরি করুন। আরও বিস্তৃত তিন-router scenario [মূল IPv6 lab](../../lessons/18-ipv6-slaac-routing.md)-এ আছে।

## শেখার লক্ষ্য

- IPv6 address, prefix ও link-local address চেনা।
- Router Advertisement, SLAAC ও Neighbor Discovery-এর ভূমিকা বোঝা।
- IPv6 forwarding ও static route configure করা।
- আলাদা topology copy-তে single-area OSPFv3 configure ও যাচাই করা।
- Client address এবং দুই দিকের route পৃথকভাবে পরীক্ষা করা।

## ১. IPv6-এর ভিত্তি

IPv6 address ১২৮ bit, আটটি hexadecimal group-এ লেখা হয়। Leading zero বাদ দেওয়া যায়; ধারাবাহিক এক বা একাধিক zero group একটি address-এ একবার `::` দিয়ে সংক্ষেপ করা যায়। যেমন `2001:0db8:0010:0000:0000:0000:0000:0001` → `2001:db8:10::1`। `/64` prefix প্রথম ৬৪ bit network অংশ নির্দেশ করে। `2001:db8::/32` documentation-এর উদাহরণ range; এই lab-এর address public internet service নয়।

**Link-local** address সাধারণত `fe80::/10` থেকে হয় এবং local link-এ ব্যবহৃত হয়। IPv6-এ broadcast নেই; multicast ও Neighbor Discovery ব্যবহৃত হয়। IPv4 ARP-এর পরিবর্তে Neighbor Discovery স্থানীয় neighbor-এর link-layer address জানতে সাহায্য করে। DAD duplicate address শনাক্ত করতে ব্যবহৃত হতে পারে।

**SLAAC**-এ host router-এর **Router Advertisement (RA)** থেকে উপযুক্ত prefix নিয়ে address তৈরি করতে পারে। Default router হিসেবে host সাধারণত RA পাঠানো router-এর link-local address ব্যবহার করে। SLAAC address পাওয়া মানেই remote subnet-এর routing বা DNS ঠিক আছে, এমন নয়; DNS পাওয়ার পদ্ধতি client ও network configuration অনুযায়ী আলাদা।

## ২. Lab topology ও base configuration

দুটি 1941 router, দুটি switch ও দুটি PC নিন। PC-A → SW1 → R1 G0/0; R1 G0/1 → R2 G0/1; R2 G0/0 → SW2 → PC-B। Device model অনুযায়ী Ethernet cable ও interface নাম নির্বাচন করুন।

```text
PC-A -- SW1 -- [R1] G0/1 ===== G0/1 [R2] -- SW2 -- PC-B
 2001:db8:10::/64    2001:db8:12::/64     2001:db8:20::/64
```

| Interface | IPv6 address / prefix | ভূমিকা |
| --- | --- | --- |
| R1 G0/0 | `2001:db8:10::1/64` | PC-A LAN ও RA |
| R1 G0/1 | `2001:db8:12::1/64` | Transit |
| R2 G0/1 | `2001:db8:12::2/64` | Transit |
| R2 G0/0 | `2001:db8:20::1/64` | PC-B LAN ও RA |
| PC-A / PC-B | নিজ নিজ LAN-এর `/64` থেকে SLAAC | Default router RA থেকে |

### R1 base configuration

Router initial dialog এলে `no` দিন। R1-এর user EXEC থেকে:

```text
enable
configure terminal
hostname R1
ipv6 unicast-routing
interface gigabitEthernet 0/0
ipv6 address 2001:db8:10::1/64
no shutdown
exit
interface gigabitEthernet 0/1
ipv6 address 2001:db8:12::1/64
no shutdown
end
```

### R2 base configuration

```text
enable
configure terminal
hostname R2
ipv6 unicast-routing
interface gigabitEthernet 0/0
ipv6 address 2001:db8:20::1/64
no shutdown
exit
interface gigabitEthernet 0/1
ipv6 address 2001:db8:12::2/64
no shutdown
end
```

`ipv6 unicast-routing` router-এ IPv6 forwarding চালু করে; RA ও host autoconfiguration support model/version অনুযায়ী পরীক্ষা করুন। PC-র **Desktop → IP Configuration**-এ IPv6 **Auto Config** বা সমতুল্য option বাছুন। প্রতিটি PC তার LAN prefix-এর IPv6 address ও default router পেয়েছে কি না GUI বা সমর্থিত `ipconfig` দিয়ে দেখুন। PC-র auto-generated পূর্ণ address lab অনুযায়ী ভিন্ন হবে; সেটি নোট করুন।

Router-এ `show ipv6 interface brief` চালিয়ে LAN ও transit interface up কি না দেখুন। R1 থেকে `ping 2001:db8:12::2` পরীক্ষা করুন। PC-তে address পাওয়া ও transit link কাজ করা **দুটি আলাদা যাচাই**।

## ৩. Lab A: IPv6 static route

Base topology-এর একটি copy ব্যবহার করুন। R1 ও R2-তে আলাদাভাবে privileged EXEC থেকে:

**R1:**

```text
configure terminal
ipv6 route 2001:db8:20::/64 2001:db8:12::2
end
show ipv6 route
```

**R2:**

```text
configure terminal
ipv6 route 2001:db8:10::/64 2001:db8:12::1
end
show ipv6 route
```

দুই routing table-এ local connected network ও remote `/64`-এর static route দেখুন। PC-A থেকে PC-B-এর **প্রকৃত SLAAC address**-এ এবং PC-B থেকে PC-A-এর প্রকৃত address-এ ping করুন। Initial neighbor discovery-তে সাময়িক timeout হতে পারে। Return route ছাড়া bidirectional ping সফল হবে ধরে নেবেন না।

## ৪. Lab B: Single-area OSPFv3

**নতুন base topology copy** ব্যবহার করুন: Lab A-এর IPv6 static route যেন না থাকে। নিচের interface-level syntax device ও IOS version-এ সমর্থিত কি না যাচাই করুন। OSPFv3 router ID এখনও IPv4-এর মতো dotted-decimal ৩২-bit identifier; এটি interface-এ IPv4 address configure করার নির্দেশ নয়। প্রতিটি router-এ ID অনন্য রাখুন।

**R1:**

```text
configure terminal
ipv6 router ospf 1
router-id 1.1.1.1
exit
interface gigabitEthernet 0/0
ipv6 ospf 1 area 0
exit
interface gigabitEthernet 0/1
ipv6 ospf 1 area 0
end
```

**R2:**

```text
configure terminal
ipv6 router ospf 1
router-id 2.2.2.2
exit
interface gigabitEthernet 0/0
ipv6 ospf 1 area 0
exit
interface gigabitEthernet 0/1
ipv6 ospf 1 area 0
end
```

এখানে দুই transit interface area 0-এ neighbor গঠনের জন্য চালু। LAN-এ অন্য router নেই; প্রয়োজনে device-supported passive interface configuration ব্যবহার করে সেখানে hello পাঠানো সীমিত করা যায়। Production-এ protocol পরিবর্তনের আগে অনুমতি ও প্রভাব যাচাই করুন।

### যাচাই

দুই router-এর privileged EXEC-এ:

```text
show ipv6 interface brief
show ipv6 ospf neighbor
show ipv6 route
```

Transit link up ও OSPFv3 neighbor `FULL` প্রত্যাশিত। R1-এ remote `2001:db8:20::/64` এবং R2-এ `2001:db8:10::/64`-এর OSPF-learned route দেখুন। তারপর PC-এর নোট করা পূর্ণ SLAAC address ব্যবহার করে উভয় দিকে ping করুন। Output, convergence ও command support simulator/model/version অনুযায়ী বদলাতে পারে; test না চালিয়ে সফল দাবি করবেন না।

## বিকল্প lab: নির্দিষ্ট link-local gateway ও static PC

মূল [IPv6 scenario](../../lessons/18-ipv6-slaac-routing.md)-তে PC0 SLAAC, কিন্তু PC1 static—তাই নির্দিষ্ট destination দিয়ে test পুনরাবৃত্তি সহজ। আগের section-এর **base topology-র একটি আলাদা copy** নিন; R1/R2-এর global address ও `ipv6 unicast-routing` আগেই দেওয়া আছে। এই পরিবর্তন শুধু বিচ্ছিন্ন lab-এ করুন।

```text
PC0 SLAAC -- R1 LAN fe80::1 -- 2001:db8:12::/64 -- R2 LAN fe80::2 -- PC1 static
 2001:db8:10::/64                                               2001:db8:20::10/64
```

**R1 LAN interface** ও **R2 LAN interface**-এ যথাক্রমে:

```text
! R1 only
configure terminal
interface gigabitEthernet 0/0
 ipv6 address fe80::1 link-local
end
show ipv6 interface brief
```

```text
! R2 only
configure terminal
interface gigabitEthernet 0/0
 ipv6 address fe80::2 link-local
end
show ipv6 interface brief
```

PC0 → **Desktop → IP Configuration → IPv6 Auto Config**; `ipconfig` বা GUI-তে তার প্রকৃত global address ও RA থেকে gateway `fe80::1` যাচাই করুন। PC1 → IPv6 Static: address `2001:db8:20::10`, prefix length `64`, gateway `fe80::2`। RA সময় নিতে পারে; model/version অনুযায়ী GUI ও output বদলায়। Link-local gateway স্থানীয় link-এর জন্য; দূরের host হিসেবে `fe80::2` ব্যবহার করবেন না। SLAAC এই উদাহরণে DNS সরবরাহের নিশ্চয়তা নয়।

### প্রথমে static, পরে একই copy-তে OSPFv3

Static stage-এ আগের **Lab A**-র route দুই router-এ প্রয়োগ করুন। `show ipv6 route`-এ R1-এ `S 2001:db8:20::/64` এবং R2-এ `S 2001:db8:10::/64` প্রত্যাশিত। PC0 থেকে `ping 2001:db8:20::10`; PC1 থেকে `ping <PC0-এর বাস্তবে পাওয়া global IPv6>` দিন। Neighbor Discovery চলাকালে প্রথম packet timeout হতে পারে।

OSPFv3-র ফল একই copy-তে আলাদা করে দেখতে হলে **শুধু এই lab-এর route** সরান; R1-এ:

```text
configure terminal
no ipv6 route 2001:db8:20::/64 2001:db8:12::2
end
show ipv6 route
```

R2-এ:

```text
configure terminal
no ipv6 route 2001:db8:10::/64 2001:db8:12::1
end
show ipv6 route
```

তারপর উপরের **Lab B**-র process 1 ও interface-level `ipv6 ospf 1 area 0` প্রতিটি সঠিক router-এ configure করুন। দুই router-এ `show ipv6 ospf neighbor` এবং `show ipv6 route` দেখুন; transit neighbor FULL এবং remote prefix `O` প্রত্যাশিত। আবার দুই দিকের PC ping চালান। Static route রেখে দিলে কম administrative distance-এর কারণে `S` দেখা যেতে পারে যদিও OSPF adjacency আছে। `show ipv6 route ospf` model সমর্থন করলে ব্যবহার করা যায়; না হলে সম্পূর্ণ `show ipv6 route` দেখুন। Unsupported OSPFv3 command বা auto-configuration ব্যর্থ হলে সীমাবদ্ধতা লিখুন, সফল দাবি করবেন না। Save চাইলে `copy running-config startup-config` দুই router-এ চালান। এই lab এখানে Packet Tracer-এ চালানো হয়নি।

## ৫. সমস্যা সমাধান

- **PC address পাচ্ছে না:** LAN link, router `ipv6 unicast-routing`, interface IPv6 address ও RA/Auto Config support পরীক্ষা করুন।
- **Address আছে, remote ping নেই:** client default router, দুই router-এর route, transit link এবং IPv6 forwarding দেখুন।
- **OSPFv3 neighbor নেই:** transit interface up, উভয় পাশে সঠিক `ipv6 ospf 1 area 0`, অনন্য router ID ও protocol support পরীক্ষা করুন।
- **ভুল route source:** static ও OSPF lab একই copy-তে মিশেছে কি না দেখুন। Configuration রাখতে পরীক্ষার পর device-এ `copy running-config startup-config` চালাতে পারেন।
- এই topology-তে একটিই transit link; OSPF নিজে বিকল্প physical path তৈরি করে না।

## ৬. কুইজ

<details><summary>১. IPv6 address কত bit?</summary>

১২৮ bit।
</details>
<details><summary>২. IPv6 কি ARP ব্যবহার করে?</summary>

না; স্থানীয় neighbor শনাক্ত করতে Neighbor Discovery ব্যবহার করে।
</details>
<details><summary>৩. SLAAC address পেলেই কি remote routing নিশ্চিত?</summary>

না; default router, forward ও return route পৃথকভাবে যাচাই করতে হবে।
</details>
<details><summary>৪. IPv6 OSPF neighbor কোন command-এ দেখা যায়?</summary>

`show ipv6 ospf neighbor`।
</details>
<details><summary>৫. `2001:db8::/32` কি এই lab-এ বাস্তব public internet service?</summary>

না; এটি documentation-এর উদাহরণ prefix।
</details>

[← আগের অধ্যায়](19-hsrp-gateway-redundancy.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](../06-security-mgmt-wireless-voip/21-acl-nat.md)
