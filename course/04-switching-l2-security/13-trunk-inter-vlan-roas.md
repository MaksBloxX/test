Language: **বাংলা (Default)** | [Switch to English](../../en/course/04-switching-l2-security/13-trunk-inter-vlan-roas.md)

# ১৩. Trunk ও Inter-VLAN Routing

**মডিউল:** ০৪ — Switching ও Layer 2 Security  
**সময়:** প্রায় ৯০ মিনিট  
**পূর্বশর্ত:** [VLAN Fundamentals](12-vlan-fundamentals.md), [Router CLI](../03-cli-core-services/08-router-cli-basics.md)  
**ল্যাব ফাইল:** [Trunk ও inter-VLAN `.pkt`](../../pkt-files/labs/lesson-06-trunk-inter-vlan.pkt); নিচের topology নিজে তৈরি করলে ফাইলের port/IP ভিন্ন হতে পারে।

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
