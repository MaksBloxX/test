Language: **বাংলা (Default)** | [Switch to English](../../en/course/04-switching-l2-security/13-trunk-inter-vlan-roas.md)

# ১৩. Trunk ও Inter-VLAN Routing

**মডিউল:** ০৪ — Switching ও Layer 2 Security  
**সময়:** প্রায় ৯০ মিনিট  
**পূর্বশর্ত:** [VLAN Fundamentals](12-vlan-fundamentals.md), [Router CLI](../03-cli-core-services/08-router-cli-basics.md)  
**ল্যাব ফাইল:** [Trunk ও inter-VLAN `.pkt`](../../labs/pkt/labs/lesson-06-trunk-inter-vlan.pkt); নিচের topology নিজে তৈরি করলে ফাইলের port/IP ভিন্ন হতে পারে।

## শেখার লক্ষ্য

- Access port ও 802.1Q trunk-এর পার্থক্য ব্যাখ্যা করা।
- দুটি switch-এর মধ্যে VLAN বহনের জন্য trunk তৈরি করা।
- Router-on-a-stick দিয়ে VLAN-গুলোর gateway তৈরি করা।
- Trunk, subinterface, routing ও client gateway যাচাই করা।

## ১. Trunk ও 802.1Q

Access port সাধারণত একটি data VLAN-এর endpoint যুক্ত করে। **Trunk** একটি link-এ একাধিক VLAN বহন করে; 802.1Q tag frame-এর VLAN শনাক্ত করতে ব্যবহৃত হয়। সাধারণ 802.1Q trunk-এ native VLAN-এর traffic ডিফল্টভাবে untagged হতে পারে। এই lab-এ native VLAN 1-এর default অপরিবর্তিত রাখা হয়েছে এবং user traffic কেবল VLAN 10 ও 20-তে; trunk-এর দুই পাশে native VLAN ও allowed VLAN সামঞ্জস্যপূর্ণ হওয়া জরুরি। বাস্তব network-এ native VLAN ও allowed list প্রতিষ্ঠানের security policy অনুযায়ী পরিকল্পনা করুন।

**Inter-VLAN routing**-এ Layer 3 device এক subnet থেকে অন্য subnet-এ packet পাঠায়। **Router-on-a-stick (ROAS)**-এ একটি router physical interface-এর একাধিক subinterface trunk দিয়ে VLAN অনুযায়ী traffic গ্রহণ করে। প্রতিটি subinterface-এ VLAN tag ও সংশ্লিষ্ট subnet-এর gateway IP থাকে।

```text
 PC0 (VLAN 10) -- Fa0/1 SW1 G0/2 == trunk == G0/1 SW2 G0/2 == trunk == R1 G0/0
                                                  |
                                                Fa0/1
                                                  |
                                            PC1 (VLAN 20)
```

উপরের চিত্রে PC1-কে SW2-এর access port Fa0/1-এ যুক্ত করুন; সে trunk port-এ যুক্ত নয়। R1 subinterface `.10` ও `.20` হলো interface number, IP address নয়।

## ২. Lab plan

দুটি 2960 switch, একটি 1941 router ও দুটি PC নিন। Switch-to-switch এবং switch-to-router link-এর জন্য Packet Tracer-এ সঠিক Ethernet cable/port নির্বাচন করুন; PC-to-switch copper straight-through ব্যবহার করুন। Link indicator active হওয়া পর্যন্ত অপেক্ষা করুন।

| Link / device | Port ও configuration |
| --- | --- |
| PC0 → SW1 | PC0 Fa0 → SW1 Fa0/1, access VLAN 10 |
| SW1 → SW2 | SW1 G0/2 → SW2 G0/1, trunk VLAN 10,20 |
| SW2 → R1 | SW2 G0/2 → R1 G0/0, trunk VLAN 10,20 |
| PC1 → SW2 | PC1 Fa0 → SW2 Fa0/1, access VLAN 20 |
| PC0 | `192.168.10.10 / 255.255.255.0`, gateway `192.168.10.1` |
| PC1 | `192.168.20.10 / 255.255.255.0`, gateway `192.168.20.1` |
| R1 G0/0.10 | VLAN 10, `192.168.10.1 / 255.255.255.0` |
| R1 G0/0.20 | VLAN 20, `192.168.20.1 / 255.255.255.0` |

### SW1 configuration

SW1-এর CLI-তে user EXEC থেকে চালান; prompt command-এর অংশ নয়:

```text
enable
configure terminal
hostname SW1
vlan 10
name OFFICE
exit
vlan 20
name LAB
exit
interface fastEthernet 0/1
switchport mode access
switchport access vlan 10
exit
interface gigabitEthernet 0/2
switchport mode trunk
switchport trunk allowed vlan 10,20
end
copy running-config startup-config
```

### SW2 configuration

```text
enable
configure terminal
hostname SW2
vlan 10
name OFFICE
exit
vlan 20
name LAB
exit
interface fastEthernet 0/1
switchport mode access
switchport access vlan 20
exit
interface range gigabitEthernet 0/1 - 2
switchport mode trunk
switchport trunk allowed vlan 10,20
end
copy running-config startup-config
```

`switchport trunk allowed vlan 10,20` তালিকাটি replace করে; বাস্তবে আগে থেকে থাকা VLAN বাদ পড়বে কি না যাচাই না করে এটি ব্যবহার করবেন না। Save prompt এলে ডিফল্ট filename গ্রহণ করুন।

### R1 configuration

Router CLI-তে initial dialog এলে `no` দিন। Interface নাম model অনুযায়ী মিলিয়ে চালান:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
no ip address
no shutdown
exit
interface gigabitEthernet 0/0.10
encapsulation dot1Q 10
ip address 192.168.10.1 255.255.255.0
exit
interface gigabitEthernet 0/0.20
encapsulation dot1Q 20
ip address 192.168.20.1 255.255.255.0
end
copy running-config startup-config
```

Physical interface এখানে IP ছাড়া চালু থাকে; প্রতিটি subinterface-এর `encapsulation dot1Q` সংশ্লিষ্ট VLAN ID নির্ধারণ করে। এই lab-এ VLAN 1-এর gateway তৈরি করা হয়নি। PC0 ও PC1-এর **Desktop → IP Configuration**-এ table অনুযায়ী static IP, mask ও gateway দিন।

## ৩. যাচাই ও packet flow

দুই switch-এ privileged EXEC-এ:

```text
show vlan brief
show interfaces trunk
show interfaces status
show mac address-table dynamic
```

Access port-এর VLAN `show vlan brief`-এ দেখুন। `show interfaces trunk`-এ link trunking এবং VLAN 10/20 allowed ও forwarding আছে কি না দেখুন; trunk port-গুলো access VLAN port-এর তালিকায় দেখানোর প্রত্যাশা করবেন না। STP convergence শেষ না হওয়া পর্যন্ত অপেক্ষা করুন।

Router-এ:

```text
show ip interface brief
show ip route
show running-config
```

G0/0 ও subinterface-গুলো সক্রিয় এবং দুই subnet connected route হিসেবে আছে কি না দেখুন। Exact output model/version অনুযায়ী ভিন্ন হতে পারে। PC0 থেকে প্রথমে `ping 192.168.10.1`, তারপর `ping 192.168.20.10` চালান; PC1 থেকে `ping 192.168.20.1` ও `ping 192.168.10.10` চালান। প্রথম packet ARP-এর সময় timeout হতে পারে।

PC0 বুঝবে PC1 অন্য subnet-এ; সে gateway-তে frame পাঠায়। SW1 ও SW2 trunk-এ VLAN 10 বহন করে R1-এ পৌঁছায়। R1 packet route করে VLAN 20-র frame-এ SW2 দিয়ে PC1-এ পাঠায়; reply বিপরীত পথে আসে। Packet Tracer-এ নিজে এই ফল যাচাই করুন।

## ৪. সমস্যা সমাধান

- **Gateway ping ব্যর্থ:** PC mask/gateway, access VLAN, trunk allowed list, router parent interface `no shutdown` ও সঠিক subinterface tag পরীক্ষা করুন।
- **একটি VLAN চলে, অন্যটি চলে না:** VLAN উভয় switch-এ আছে কি না, trunk-এ allowed/forwarding এবং subinterface IP/mask দেখুন।
- **Cross-VLAN ping ব্যর্থ:** দুই PC gateway, routing table এবং দুই দিকের gateway ping পরীক্ষা করুন; ACL থাকলে সেটিও দেখুন।
- **Trunk up নয়:** port/cable, উভয় প্রান্তে trunk mode, native VLAN ও switch model-এর command support যাচাই করুন।
- এই lab-এ কোনো বাহ্যিক network বা internet route নেই; inter-VLAN ping সফল হওয়া internet access প্রমাণ করে না।

## অতিরিক্ত lab: trunk allowed VLAN fault

এই section শুধু উপরের **দুই-switch ROAS topology**-র জন্য, নিচের single-switch office lab-এর জন্য নয়। একটি আলাদা baseline `.pkt` copy save করুন। SW1 G0/2 ↔ SW2 G0/1 এবং SW2 G0/2 ↔ R1 G0/0 trunk-এ VLAN 10/20, উভয় switch-এ VLAN existence, PC0/PC1 gateway এবং উভয় দিকের inter-VLAN ping আগে যাচাই করুন। `show interfaces trunk` ও `show vlan brief` দুই switch-এ রেকর্ড করুন।

শুধু বিচ্ছিন্ন copy-তে **SW1 G0/2** থেকে VLAN 10 অপসারণ করুন:

```text
enable
configure terminal
interface gigabitEthernet 0/2
 switchport trunk allowed vlan remove 10
end
show interfaces trunk
```

SW1/SW2 উভয় প্রান্তের allowed ও forwarding VLAN তালিকা দেখুন। PC0 (VLAN 10, SW1) থেকে gateway `192.168.10.1` এবং PC1 `192.168.20.10` ping প্রত্যাশিতভাবে ব্যর্থ হতে পারে; PC1 থেকে নিজের gateway `192.168.20.1` এখনও চলতে পারে কারণ তার path এই SW1–SW2 link পার হয় না। একা ping failure root cause প্রমাণ করে না: trunk তালিকা ও baseline মিলান।

**Restore শুধুই বাদ দেওয়া VLAN:** SW1-এ:

```text
configure terminal
interface gigabitEthernet 0/2
 switchport trunk allowed vlan add 10
end
show interfaces trunk
```

VLAN 10 ও 20 আবার expected allowed/forwarding কি না এবং উভয় দিকের gateway ও inter-VLAN ping দেখুন। `add`/`remove` তালিকার অংশ বদলায়; `switchport trunk allowed vlan 10,20` পুরো allowed list replace করতে পারে। বাস্তব network-এ যেকোনো change-এর আগে সম্পূর্ণ baseline, অনুমতি ও rollback পরিকল্পনা অপরিহার্য। Simulator/version অনুযায়ী command ও convergence ভিন্ন হতে পারে; এই lab এখানে চালানো হয়নি।

## Integrated lab: VLAN, DHCP, DNS ও HTTP অফিস

এটি আগের lab থেকে **আলাদা topology ও address plan**; দুইটি config মিশিয়ে দেবেন না। একটি router R1, switch SW1, PC0, PC1 ও Server0 ব্যবহার করুন। পুরোনো [office project](../../lessons/08-final-project.md)-এর scenario এখানে অন্তর্ভুক্ত; চাইলে সংরক্ষিত [Packet Tracer file](../../labs/pkt/labs/lesson-08-final-project.pkt) খুলে আগে তার প্রকৃত অবস্থা ও port মিলিয়ে নিন। নিচের build নিজে চালিয়ে পরীক্ষা করুন।

```text
 R1 G0/0 -- trunk -- G0/1 SW1
                         |-- Fa0/1 PC0     VLAN 10, DHCP
                         |-- Fa0/2 PC1     VLAN 20, DHCP
                         `-- Fa0/3 Server0 VLAN 10, 192.168.10.100
```

| Device | IP / mask | Gateway / DNS |
| --- | --- | --- |
| R1 G0/0.10 | `192.168.10.1/24` | VLAN 10 gateway |
| R1 G0/0.20 | `192.168.20.1/24` | VLAN 20 gateway |
| PC0 / PC1 | DHCP, যথাক্রমে VLAN 10 / 20 | `.10.1` / `.20.1`; DNS `192.168.10.100` |
| Server0 | `192.168.10.100/24` static | gateway `192.168.10.1`, DNS `192.168.10.100` |

PC ও server-এর FastEthernet থেকে নির্দেশিত SW1 access port এবং R1 G0/0 থেকে SW1 G0/1-এ copper straight-through সংযোগ দিন; model অনুযায়ী interface নাম যাচাই করুন। **SW1 CLI**-তে:

```text
enable
configure terminal
hostname SW1
vlan 10
 name CSE
 exit
vlan 20
 name EEE
 exit
interface fastEthernet 0/1
 switchport mode access
 switchport access vlan 10
 exit
interface fastEthernet 0/2
 switchport mode access
 switchport access vlan 20
 exit
interface fastEthernet 0/3
 switchport mode access
 switchport access vlan 10
 exit
interface gigabitEthernet 0/1
 switchport mode trunk
 exit
end
copy running-config startup-config
show vlan brief
show interfaces trunk
```

**R1 CLI**-তে, ঠিক এই বিচ্ছিন্ন lab plan অনুযায়ী:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 no shutdown
 exit
interface gigabitEthernet 0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
 exit
interface gigabitEthernet 0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
 exit
ip dhcp excluded-address 192.168.10.1 192.168.10.100
ip dhcp excluded-address 192.168.20.1 192.168.20.10
ip dhcp pool VLAN10
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 dns-server 192.168.10.100
 exit
ip dhcp pool VLAN20
 network 192.168.20.0 255.255.255.0
 default-router 192.168.20.1
 dns-server 192.168.10.100
 exit
end
copy running-config startup-config
show ip interface brief
show ip route
show ip dhcp binding
show ip dhcp pool
```

উভয় save prompt-এ default filename গ্রহণ করুন। Server0 → **Desktop → IP Configuration**-এ table-এর static মান দিন; **Services → DNS → On** করে A record `www.office.local` → `192.168.10.100` যোগ করুন। **Services → HTTP → On** করে `index.html`-এ নিজস্ব পরীক্ষামূলক শিরোনাম রাখতে পারেন। দুই PC-র **Desktop → IP Configuration → DHCP** নির্বাচন করুন। Exclusion-এর পরে সাধারণত `.10.101` ও `.20.11` থেকে lease পাওয়া যেতে পারে, কিন্তু পূর্বের lease বা simulator behavior অনুযায়ী address বদলাতে পারে; `ipconfig`-এ প্রকৃত মান দেখুন।

PC0 থেকে `ping 192.168.10.1`, PC1 থেকে `ping 192.168.20.1`, দুই PC থেকে `ping 192.168.10.100` ও একে অপরের **প্রকৃত DHCP address**-এ ping করুন। দুই browser-এ `http://192.168.10.100` এবং `http://www.office.local` পরীক্ষা করুন। IP দিয়ে site চললেও নাম না চললে client DNS, DNS service ও A record দেখুন; দুটিই না চললে IP/gateway, trunk, tag ও HTTP service যাচাই করুন। নতুন site যোগ করলে তার DNS record ও সংশ্লিষ্ট server-এর HTTP আলাদাভাবে যাচাই করুন। প্রথম ping ARP-এ timeout হতে পারে; exact TTL-কে সফলতার একমাত্র মানদণ্ড ধরবেন না। Save করা configuration reboot-এর জন্য; এটি বর্তমানে ভুল routing নিজে ঠিক করে না। কোনো Packet Tracer ফল এখানে চালিয়ে নিশ্চিত করা হয়নি।

## ৫. কুইজ

<details><summary>১. Trunk-এর উদ্দেশ্য কী?</summary>

একটি link-এ একাধিক VLAN বহন করা।
</details>
<details><summary>২. ROAS-এ VLAN 10-এর tag নির্ধারণ করতে কোন command?</summary>

সংশ্লিষ্ট router subinterface-এ `encapsulation dot1Q 10`।
</details>
<details><summary>৩. PC-এর gateway কী হবে?</summary>

নিজের VLAN/subnet-এর router subinterface IP।
</details>
<details><summary>৪. Allowed ও forwarding trunk VLAN কোথায় দেখবেন?</summary>

Switch-এ `show interfaces trunk`।
</details>
<details><summary>৫. Native VLAN traffic সবসময় tagged ধরে নেওয়া কি ঠিক?</summary>

না; সাধারণ 802.1Q trunk-এ native VLAN traffic ডিফল্টভাবে untagged হতে পারে।
</details>

[← আগের অধ্যায়](12-vlan-fundamentals.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](14-switching-stp-etherchannel.md)
