Language: **বাংলা (Default)** | [Switch to English](../../en/course/04-switching-l2-security/15-multilayer-switch-svi.md)

# ১৫. Multilayer Switch ও SVI

**মডিউল:** ০৪ — Switching ও Layer 2 Security  
**সময়:** প্রায় ৮০ মিনিট  
**পূর্বশর্ত:** [VLAN Fundamentals](12-vlan-fundamentals.md) এবং [Trunk ও Inter-VLAN Routing](13-trunk-inter-vlan-roas.md)  
**ল্যাব ফাইল:** এই অধ্যায়ের জন্য নতুন `.pkt` নেই; Packet Tracer-এ নিচের topology নিজে তৈরি ও যাচাই করুন।

## শেখার লক্ষ্য

- Layer 2 switch ও multilayer switch-এর ভূমিকা আলাদা করা।
- SVI ও VLAN gateway-এর সম্পর্ক ব্যাখ্যা করা।
- দুটি VLAN ও SVI configure করে `ip routing` চালু করা।
- Interface, routing table ও উভয় দিকে ping পরীক্ষা করা।

## ১. Multilayer switch ও SVI কী?

Layer 2 switching মূলত একই VLAN-এর মধ্যে MAC address দিয়ে frame forward করে। একটি **multilayer switch** উপযুক্ত model ও configuration-এ Layer 3 routing-ও করতে পারে। **Switch Virtual Interface (SVI)** হলো একটি VLAN-এর সঙ্গে যুক্ত virtual Layer 3 interface; এর IP ওই VLAN-এর host-দের default gateway হতে পারে। সব switch model বা simulator feature একইভাবে সমর্থন করে না।

পূর্বের router-on-a-stick lab-এ আলাদা router subinterface দিয়ে VLAN route করা হয়েছে। এখানে multilayer switch-এর SVI-গুলো gateway এবং একই switch packet route করে। Trunk কেবল একাধিক VLAN অন্য device বা switch-এ বহন করার জন্য দরকার; নিচের এক-switch lab-এ কোনো trunk নেই।

```text
 VLAN 10: 192.168.10.0/24           VLAN 20: 192.168.20.0/24
 PC0 .10 -- Fa0/1  [ 3560 multilayer switch ]  Fa0/3 -- PC2 .10
 PC1 .11 -- Fa0/2  [ SVI .10.1 <-> SVI .20.1 ] Fa0/4 -- PC3 .11
                         Layer 3 routing
```

Switch প্রতিটি VLAN-এর ভেতরে frame switch করে। ভিন্ন subnet-এ পাঠানোর সময় client নিজের gateway SVI-তে frame পাঠায়; `ip routing` চালু থাকলে switch routing table অনুযায়ী packet অন্য VLAN-এ forward করতে পারে। ACL বা অন্য policy থাকলে traffic সীমিত হতে পারে।

## ২. Lab: দুটি VLAN, দুটি gateway

Packet Tracer-এ একটি **3560 multilayer switch** ও চারটি PC নিন। Copper straight-through cable দিয়ে PC0–PC3 যথাক্রমে Fa0/1–Fa0/4-এ যুক্ত করুন। Model ও port naming আলাদা হলে table মিলিয়ে নিন।

| Device | Switch port / VLAN | IPv4 / mask | Gateway |
| --- | --- | --- | --- |
| PC0 | Fa0/1 / 10 | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| PC1 | Fa0/2 / 10 | `192.168.10.11 / 255.255.255.0` | `192.168.10.1` |
| PC2 | Fa0/3 / 20 | `192.168.20.10 / 255.255.255.0` | `192.168.20.1` |
| PC3 | Fa0/4 / 20 | `192.168.20.11 / 255.255.255.0` | `192.168.20.1` |
| SW1 SVI | VLAN 10 | `192.168.10.1 / 255.255.255.0` | — |
| SW1 SVI | VLAN 20 | `192.168.20.1 / 255.255.255.0` | — |

প্রতিটি PC-তে **Desktop → IP Configuration**-এ IP, mask ও gateway দিন। Switch CLI-তে user EXEC থেকে নিচের command চালান; prompt command-এর অংশ নয়:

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
interface range fastEthernet 0/1 - 2
switchport mode access
switchport access vlan 10
exit
interface range fastEthernet 0/3 - 4
switchport mode access
switchport access vlan 20
exit
interface vlan 10
ip address 192.168.10.1 255.255.255.0
no shutdown
exit
interface vlan 20
ip address 192.168.20.1 255.255.255.0
no shutdown
exit
ip routing
end
copy running-config startup-config
```

`interface vlan 10` ও `interface vlan 20` যথাক্রমে দুই SVI configure করে; `ip routing` switch-এ Layer 3 forwarding চালু করে। Configuration save করার prompt এলে ডিফল্ট filename গ্রহণ করুন। বাস্তব device-এ কোনো পরিবর্তনের আগে অনুমতি ও model support যাচাই করুন।

## ৩. যাচাই ও packet flow

SW1-এর privileged EXEC mode-এ:

```text
show vlan brief
show ip interface brief
show ip route
show running-config
```

VLAN 10 ও 20-তে সঠিক access port দেখুন। উভয় SVI `up/up` এবং routing table-এ `192.168.10.0/24` ও `192.168.20.0/24` connected route প্রত্যাশিত। SVI `no shutdown` করা যথেষ্ট নাও হতে পারে: VLAN active এবং সাধারণত ওই VLAN-এ অন্তত একটি active forwarding Layer 2 port থাকতে হয়। Exact state ও output device/version অনুযায়ী যাচাই করুন।

PC0-এর command prompt-এ:

```text
ipconfig
ping 192.168.10.1
ping 192.168.20.10
```

PC2 থেকে `ping 192.168.20.1` ও `ping 192.168.10.10` চালান। প্রথম ping-এর একটি packet ARP resolution-এর কারণে timeout হতে পারে; আবার চেষ্টা করুন। PC0 স্থানীয় gateway-এর MAC খুঁজে তার কাছে frame পাঠায়, SW1 route lookup করে VLAN 20-তে নতুন local frame পাঠায়; উত্তর ফেরার পথও পরীক্ষা করুন। এই lab-এর বাইরে কোনো internet route configure করা নেই।

## Controlled fault lab: SVI state ও Layer 3 forwarding

উপরের topology আগে সচল করে একটি **আলাদা simulator copy** save করুন। একই VLAN-এর PC0 ↔ PC1, দুই gateway এবং PC0 ↔ PC2 ping, `show vlan brief`, `show ip interface brief`, `show ip route` ও `show running-config` রেকর্ড করুন। নিচের দুটি fault একবারে একটি করে শুধু বিচ্ছিন্ন lab-এ পরীক্ষা করুন; production-এ নয়।

### Fault A: Layer 3 forwarding বন্ধ

SW1-এ:

```text
configure terminal
no ip routing
end
show running-config
show ip interface brief
show ip route
```

PC0 → PC1 (একই VLAN), PC0 → `192.168.10.1` ও PC0 → PC2 (`192.168.20.10`) আবার পরীক্ষা করুন। একই VLAN-এর switching ও স্থানীয় gateway ping চলতে পারে, কিন্তু VLAN-এর মধ্যে forwarding ব্যর্থ হওয়ার প্রত্যাশা। SVI `up/up` একাই inter-VLAN routing চালু থাকার প্রমাণ নয়। Exact output model অনুযায়ী বদলাতে পারে।

SW1-এ `configure terminal`, `ip routing`, `end` দিয়ে restore করুন; দুই দিকের inter-VLAN ping ও route পুনরায় যাচাই করুন।

### Fault B: VLAN 20-তে সব forwarding access link বন্ধ

আগে restore ও baseline যাচাই করুন। এই নির্দিষ্ট topology-তে Fa0/3–4 ছাড়া VLAN 20 বহনকারী অন্য active port/trunk নেই নিশ্চিত হয়ে SW1-এ:

```text
configure terminal
interface range fastEthernet 0/3 - 4
 shutdown
end
show vlan brief
show ip interface brief
show interfaces status
```

VLAN 20 SVI-র operational state ও route কী বদলায় তা **পর্যবেক্ষণ** করুন; SVI autostate model/platform অনুযায়ী ভিন্ন হতে পারে। উভয় port `no shutdown` দিয়ে ফিরিয়ে, convergence অপেক্ষা করে SVI ও PC0 ↔ PC2 ping পুনরায় test করুন। যদি অন্য VLAN 20 trunk বা active port থাকে, SVI up থাকতে পারে। ফল, সংশোধন ও সময় নথিবদ্ধ করুন; configuration ঠিক হলে প্রয়োজনমতো save করুন। এই lab Packet Tracer-এ এখানে চালানো হয়নি।

## ৪. সমস্যা সমাধান

- **SVI down:** VLAN তৈরি ও active কি না, সংশ্লিষ্ট access port up/forwarding কি না এবং SVI `no shutdown` কি না দেখুন।
- **Gateway ping চলে, অন্য VLAN-এ চলে না:** `show ip route`-এ connected route ও `ip routing` দেখুন; দুই PC-র IP, mask ও gateway যাচাই করুন।
- **একই VLAN-এ ping ব্যর্থ:** cable, port status, VLAN assignment, duplicate IP ও mask পরীক্ষা করুন।
- **Route থাকলেও traffic blocked:** প্রযোজ্য ACL বা অন্য policy দেখুন। একটি simulator-এ command বা feature না চললে model/version support পরীক্ষা করুন; বাস্তবে কাজ হয়েছে ধরে নেবেন না।

## ৫. কুইজ

<details><summary>১. SVI কী?</summary>

একটি VLAN-এর সঙ্গে যুক্ত virtual Layer 3 interface।
</details>
<details><summary>২. VLAN 10-এর PC-র default gateway কী?</summary>

এই lab-এ VLAN 10 SVI-এর `192.168.10.1`।
</details>
<details><summary>৩. Multilayer switch-এ routing চালু করতে এখানে কোন command?</summary>

Global configuration mode-এ `ip routing`।
</details>
<details><summary>৪. SVI-তে `no shutdown` দিলেই কি সেটি নিশ্চিত up/up হবে?</summary>

না; VLAN ও সংশ্লিষ্ট Layer 2 port-এর operational state-ও প্রয়োজন।
</details>
<details><summary>৫. এই topology-তে trunk কেন লাগছে না?</summary>

সব endpoint একটি switch-এর access port-এ যুক্ত; অন্য device-এ এক link দিয়ে একাধিক VLAN বহন করা হচ্ছে না।
</details>

[← আগের অধ্যায়](14-switching-stp-etherchannel.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](16-dhcp-snooping-dai.md)
