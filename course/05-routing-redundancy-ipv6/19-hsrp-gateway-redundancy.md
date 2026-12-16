Language: **বাংলা (Default)** | [Switch to English](../../en/course/05-routing-redundancy-ipv6/19-hsrp-gateway-redundancy.md)

# ১৯. HSRP: Gateway Redundancy

**মডিউল:** ০৫ — Routing, Redundancy ও IPv6  
**সময়:** প্রায় ৯০ মিনিট  
**পূর্বশর্ত:** [Static Routing](17-static-default-routing.md), [VLAN ও Layer 2](../04-switching-l2-security/12-vlan-fundamentals.md)  
**ল্যাব ফাইল:** নতুন `.pkt` নেই; নিচের topology নিজে তৈরি করুন। অতিরিক্ত upstream ও return-route scenario [বিস্তারিত মূল lab](../../lessons/17-hsrp-gateway-redundancy.md)-এ আছে।

## শেখার লক্ষ্য

- Default gateway-এর single point of failure ও HSRP virtual IP ব্যাখ্যা করা।
- Active/standby, priority ও preempt-এর ভূমিকা বোঝা।
- দুটি router-এ একই HSRP group configure করা।
- Gateway failover ও recovery নিজে পরীক্ষা করা।
- Gateway failover ও upstream routing-এর পার্থক্য শনাক্ত করা।

## ১. HSRP কী?

একটি host সাধারণত একটি default gateway ব্যবহার করে। সেই gateway router বন্ধ হলে host-এর অন্য network-এ যাওয়া থেমে যেতে পারে। **Hot Standby Router Protocol (HSRP)** একই LAN-এ একাধিক router-কে একটি **virtual IP (VIP)** ও virtual MAC-সহ gateway group তৈরি করতে দেয়। Host-এর gateway হিসেবে VIP ব্যবহার হয়, কোনো এক router-এর physical IP নয়।

```text
                         R1 G0/0: 192.168.50.2/24 (priority 120)
                        /
PC0 -- SW1 (VLAN 10) --+-- virtual gateway: 192.168.50.1
                        \
                         R2 G0/0: 192.168.50.3/24 (priority 100)
```

**Active** router VIP-এর gateway traffic পরিচালনা করে; **standby** প্রয়োজন হলে দায়িত্ব নিতে পারে। Higher priority election-এ প্রাধান্য পায়; **preempt** enabled থাকলে উচ্চ priority router পরে ফিরে এসে active হওয়ার চেষ্টা করতে পারে। Actual state, hello/hold timer, reachability ও device support যাচাই করতে হয়। HSRP নিজে upstream route, return route বা internet access তৈরি করে না।

## ২. Lab topology ও address plan

দুটি 1941 router, একটি 2960 switch ও একটি PC নিন। PC0 → SW1 Fa0/1; R1 G0/0 → SW1 Fa0/2; R2 G0/0 → SW1 Fa0/3 সংযোগ করুন। সব port VLAN 10-এর access port। Model অনুযায়ী interface ও cable বাছুন।

| Device | Interface | IP / mask | Gateway / HSRP |
| --- | --- | --- | --- |
| PC0 | Fa0 | `192.168.50.10 / 255.255.255.0` | `192.168.50.1` |
| R1 | G0/0 | `192.168.50.2 / 255.255.255.0` | group 1, priority 120, preempt |
| R2 | G0/0 | `192.168.50.3 / 255.255.255.0` | group 1, priority 100 |
| Virtual gateway | VLAN 10 | `192.168.50.1` | উভয় router-এ একই VIP |

PC0 → **Desktop → IP Configuration**-এ IP, mask ও gateway দিন। এই lab কেবল gateway election ও VIP reachability পরীক্ষা করে; কোনো upstream destination configure করা নেই।

### SW1 configuration

```text
enable
configure terminal
hostname SW1
vlan 10
name CLIENTS
exit
interface range fastEthernet 0/1 - 3
switchport mode access
switchport access vlan 10
end
copy running-config startup-config
```

### R1 configuration

Router CLI-তে initial dialog এলে `no` দিন। R1-এর user EXEC থেকে:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.50.2 255.255.255.0
standby 1 ip 192.168.50.1
standby 1 priority 120
standby 1 preempt
no shutdown
end
copy running-config startup-config
```

### R2 configuration

R2-এর user EXEC থেকে:

```text
enable
configure terminal
hostname R2
interface gigabitEthernet 0/0
ip address 192.168.50.3 255.255.255.0
standby 1 ip 192.168.50.1
standby 1 priority 100
no shutdown
end
copy running-config startup-config
```

Interface নাম model অনুযায়ী বদলান। Group ID, VIP, subnet ও VLAN উভয় পাশে সামঞ্জস্যপূর্ণ হতে হবে। R1 ও R2-তে একই HSRP version ব্যবহার করুন; এই উদাহরণে version পরিবর্তন করা হয়নি। Save prompt এলে default filename গ্রহণ করুন।

## ৩. স্বাভাবিক অবস্থায় যাচাই

প্রতিটি router-এর privileged EXEC-এ:

```text
show ip interface brief
show standby brief
show standby
```

দুটি LAN interface `up/up`, একই group/VIP এবং convergence-এর পরে সাধারণত R1 active ও R2 standby প্রত্যাশিত। `show standby`-এ state, priority ও peer দেখুন। Exact output ও timer model/version অনুযায়ী আলাদা হতে পারে। SW1-এ `show vlan brief` ও `show interfaces status` দিয়ে তিনটি port একই VLAN-এ up কি না দেখুন। PC0-তে `ipconfig` ও `ping 192.168.50.1` পরীক্ষা করুন; প্রথম packet ARP-এর জন্য timeout হতে পারে।

## ৪. Failover ও recovery পরীক্ষা

1. বিচ্ছিন্ন lab-এ R1-এর CLI-তে LAN interface সাময়িক shutdown করুন:

```text
configure terminal
interface gigabitEthernet 0/0
shutdown
end
```

2. Hold timer/convergence-এর জন্য অপেক্ষা করুন। R2-তে `show standby brief` চালিয়ে সে active হয়েছে কি না দেখুন। PC0 থেকে আবার `ping 192.168.50.1` পরীক্ষা করুন; failover চলাকালে সাময়িক loss হতে পারে। এই পরীক্ষা VIP election ও reachability যাচাই করে, remote destination পর্যন্ত traffic নয়।
3. R1-এর interface আবার চালু করুন:

```text
configure terminal
interface gigabitEthernet 0/0
no shutdown
end
```

4. State স্থিতিশীল হলে R1-এ preempt ও higher priority-এর কারণে আবার active হয় কি না দুই router-এ `show standby brief` দিয়ে যাচাই করুন। Simulator/version অনুযায়ী সময় ও আচরণ ভিন্ন হতে পারে। Lab পরীক্ষা নিজে না চালালে failover সফল দাবি করবেন না।

## ৫. Upstream failure কেন আলাদা?

LAN interface সচল থাকলে active router-এর WAN/উপরের link নষ্ট হলেও HSRP সবসময় সেটি নিজে থেকে বুঝে role বদলায় না। উপযুক্ত **interface tracking** priority কমিয়ে role change-এ সাহায্য করতে পারে, কিন্তু command ও support device অনুযায়ী আলাদা। দুই router-এ যথাযথ upstream route এবং remote network-এ সঠিক return path-ও দরকার।

[বিস্তারিত মূল lab](../../lessons/17-hsrp-gateway-redundancy.md)-এ R1 ও R2-এর আলাদা upstream link এবং R3 test target-এর একটি উদাহরণ আছে। সেটি build করলে interface, forward ও return route এবং **বাস্তবে কোন failure বন্ধ করা হয়েছে** পৃথকভাবে যাচাই করুন। শুধু VIP ping করে upstream failover প্রমাণ হয় না।

### Extended lab: R3 পর্যন্ত দুইটি পথ ও WAN tracking

পূর্বের baseline `.pkt`-র একটি আলাদা copy নিন। একটি R3 (1941) যোগ করে R1 G0/1 ↔ R3 G0/0 এবং R2 G0/1 ↔ R3 G0/1 সংযোগ দিন; model অনুযায়ী Ethernet cable ও port মিলান। PC0 ও HSRP LAN অপরিবর্তিত। R3 loopback কেবল isolated test target, বাস্তব Internet নয়।

```text
                         10.0.13.0/30
PC0 -- SW1 -- R1 G0/1 .1 ------------- .2 G0/0 R3 -- Lo0 198.51.100.10/32
         `--- R2 G0/1 .1 ------------- .2 G0/1 R3
                         10.0.23.0/30
```

**R1-এ** WAN ও তার test default route যোগ করুন:

```text
enable
configure terminal
interface gigabitEthernet 0/1
 ip address 10.0.13.1 255.255.255.252
 no shutdown
 exit
ip route 0.0.0.0 0.0.0.0 10.0.13.2
end
show ip interface brief
show ip route
```

**R2-এ** WAN, তার default এবং R2 preempt যোগ করুন (মূল baseline-এ R2 preempt ছিল না):

```text
enable
configure terminal
interface gigabitEthernet 0/0
 standby 1 preempt
 exit
interface gigabitEthernet 0/1
 ip address 10.0.23.1 255.255.255.252
 no shutdown
 exit
ip route 0.0.0.0 0.0.0.0 10.0.23.2
end
show ip interface brief
show ip route
```

**R3-এ** দুটি পৃথক link, test loopback ও LAN-এর দুটি return path configure করুন:

```text
enable
configure terminal
hostname R3
interface gigabitEthernet 0/0
 ip address 10.0.13.2 255.255.255.252
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 10.0.23.2 255.255.255.252
 no shutdown
 exit
interface loopback 0
 ip address 198.51.100.10 255.255.255.255
 exit
ip route 192.168.50.0 255.255.255.0 10.0.13.1
ip route 192.168.50.0 255.255.255.0 10.0.23.1
end
show ip interface brief
show ip route 192.168.50.0
```

উভয় HQ router-এ `show standby brief`, সব router-এ `show ip route` এবং PC0 থেকে `ping 192.168.50.1` ও `ping 198.51.100.10` দিয়ে baseline রেকর্ড করুন। R3-র equal-cost return route দুটোই ব্যবহার হতে পারে; actual route ও ping test না করে ফল ধরে নেবেন না। Packet Tracer-এ R1 **পুরো power off** করে convergence-এর পর R2 Active, R3-এর R2-গামী return path ও দুই ping আবার যাচাই করুন। তারপর R1 চালু করে preempt-এর পর নতুন test চালান। কেবল R1 LAN shutdown করলে R3-র সচল R1 WAN-এ return packet গিয়ে blackhole হতে পারে।

**ঐচ্ছিক WAN-only test:** প্রথমে R1/R2 স্বাভাবিক অবস্থায় ফিরিয়ে নিন। Model/IOS support করলে শুধু R1-এর LAN interface-এ tracking যোগ করুন:

```text
enable
configure terminal
interface gigabitEthernet 0/0
 standby 1 track gigabitEthernet 0/1 30
end
show standby
```

R1-এর priority `120`; G0/1 down হলে decrement 30 → `90`। R2 priority `100` এবং উপরে preempt চালু থাকায় R2 Active হওয়ার চেষ্টা করতে পারে। আলাদা lab copy-তে R1 G0/1 `shutdown` দিন, convergence-এর পর দুই router-এ `show standby`, R3-তে `show ip route 192.168.50.0` এবং PC-তে remote ping পর্যবেক্ষণ করুন। শেষে R1 G0/1-এ `no shutdown`, state ও ping পুনরায় যাচাই করুন। WAN link up থেকেও তার পরের network ব্যর্থ হলে কেবল interface tracking সেটি শনাক্ত করে না। Command unsupported হলে `% Invalid input` নথিবদ্ধ করে tracking test বাদ দিন। সব পরীক্ষাই প্রত্যাশিত ফল—এখানে Packet Tracer-এ চালানো হয়নি।

## ৬. সমস্যা সমাধান

- **দুটি router-ই active:** LAN link/VLAN, একই group ও VIP, HSRP version এবং দুই router-এর মধ্যে HSRP যোগাযোগ দেখুন।
- **VIP ping ব্যর্থ:** PC mask/gateway, VLAN port, router IP ও interface `no shutdown` পরীক্ষা করুন।
- **R1 ফিরে এলেও active নয়:** priority, `preempt`, state ও convergence time দেখুন।
- **VIP ঠিক কিন্তু remote network ব্যর্থ:** upstream interface, route, return path ও policy পরীক্ষা করুন; HSRP একা এগুলো ঠিক করে না।

## ৭. কুইজ

<details><summary>১. PC-এর default gateway কোন address?</summary>

এই lab-এ HSRP VIP `192.168.50.1`।
</details>
<details><summary>২. Active ও standby state কোথায় দেখবেন?</summary>

`show standby brief` বা `show standby`।
</details>
<details><summary>৩. Preempt কেন দরকার হতে পারে?</summary>

উচ্চ priority router ফিরে এলে active ভূমিকা পুনরায় নিতে পারার জন্য।
</details>
<details><summary>৪. শুধু WAN down হলে কি HSRP সবসময় failover করবে?</summary>

না; উপযুক্ত tracking বা অন্য নকশা প্রয়োজন হতে পারে।
</details>
<details><summary>৫. VIP ping সফল মানেই কি remote service reachable?</summary>

না; upstream ও return routing এবং service আলাদাভাবে পরীক্ষা করতে হবে।
</details>

[← আগের অধ্যায়](18-dynamic-routing-ospf.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](20-ipv6-slaac-routing.md)
