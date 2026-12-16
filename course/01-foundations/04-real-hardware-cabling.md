Language: **বাংলা (Default)** | [Switch to English](../../en/course/01-foundations/04-real-hardware-cabling.md)

# ০৪. বাস্তব হার্ডওয়্যার ও কেবলিং

**মডিউল:** ০১ — Networking Foundations  
**সময়:** প্রায় ৭৫ মিনিট  
**পূর্বশর্ত:** [MAC, Ethernet ও ARP](03-mac-ethernet-arp.md)  
**ল্যাব:** Packet Tracer-এ নিচের topology তৈরি করুন; আসল কেবল তৈরির কাজ প্রশিক্ষকের তত্ত্বাবধানে করুন।

## শেখার লক্ষ্য

- Router, switch, hub ও access point-এর ভূমিকা এবং port চেনা।
- Ethernet, console, fibre, coaxial ও serial মাধ্যমের ব্যবহার তুলনা করা।
- T568A/T568B, straight-through ও crossover পার্থক্য ব্যাখ্যা করা।
- Rack, patch panel এবং নিরাপদ link যাচাইয়ের প্রাথমিক ধাপ বোঝা।

## ১. ডিভাইস ও port

Router এক network থেকে অন্য network-এ packet পাঠায়। Switch একটি LAN-এ port-এর মধ্যে frame forward করে; managed switch-এ VLAN ও management configuration থাকতে পারে। Hub পুরোনো shared-medium device: incoming signal অন্য port-গুলোতে পুনরাবৃত্তি করে, switch-এর মতো MAC table দিয়ে selective forwarding করে না। Access point বেতার client-কে LAN-এর সঙ্গে যুক্ত করে।

```text
Internet/WAN -- Router -- Switch -- PC
                           |   \-- Access point ))) Laptop
                           +------ Server
```

Ethernet port ছাড়াও device-এ **console port** স্থানীয় management-এর জন্য, uplink/SFP slot fibre বা অন্য compatible transceiver-এর জন্য এবং power সংযোগ থাকে। Model অনুযায়ী label ও feature বদলায়। Link LED জ্বললেই IP বা application ঠিক আছে ধরে নেবেন না।

## ২. Copper Ethernet ও pinout

Twisted-pair cable-এর তারগুলো জোড়ায় প্যাঁচানো থাকে, যা interference কমাতে সাহায্য করে। Ethernet-এ প্রচলিত 8P8C connector-কে সাধারণত RJ-45 বলা হয়। Cat5e, Cat6 ইত্যাদির বাস্তব speed ও distance cable, installation ও standard-এর ওপর নির্ভর করে; সাধারণ copper Ethernet channel-এর সীমা প্রায় ১০০ মিটার, কিন্তু সব প্রযুক্তির জন্য এটি সার্বজনীন নিয়ম নয়।

Connector-এর পরিচিত orientation-এ pin 1 থেকে 8 পর্যন্ত তারের রং:

| Pin | T568A | T568B |
| --- | --- | --- |
| 1 | White/Green | White/Orange |
| 2 | Green | Orange |
| 3 | White/Orange | White/Green |
| 4 | Blue | Blue |
| 5 | White/Blue | White/Blue |
| 6 | Orange | Green |
| 7 | White/Brown | White/Brown |
| 8 | Brown | Brown |

একই standard দুই প্রান্তে থাকলে সাধারণত **straight-through**; এক প্রান্ত A ও অন্য প্রান্ত B হলে **crossover**। আধুনিক অনেক Ethernet interface auto-MDIX সমর্থন করে, তাই ভুল cable type-ও কাজ করতে পারে; device support যাচাই করুন। Pair untwist খুব বেশি করবেন না, cable বাঁকানো বা টানার সময় প্রস্তুতকারকের সীমা মানুন।

```text
Straight:  T568B [1 2 3 4 5 6 7 8] ---- [1 2 3 4 5 6 7 8] T568B
Crossover: T568A [1 2 3 4 5 6 7 8] ---- [1 2 3 4 5 6 7 8] T568B
```

## ৩. Console, fibre ও অন্যান্য মাধ্যম

Console/rollover বা USB console management-এর জন্য ব্যবহৃত হয়; এটি সাধারণ Ethernet data link নয়। উপযুক্ত driver ও terminal settings প্রয়োজন; অনেক Cisco device-এ `9600`, `8 data bits`, `no parity`, `1 stop bit`, `no flow control` ডিফল্ট, তবে model-এর documentation যাচাই করুন।

Fibre আলোক সংকেতে data বহন করে; single-mode ও multimode fibre, optic এবং connector-কে উভয় প্রান্তে compatible হতে হবে। SFP হলো অপসারণযোগ্য transceiver form factor, নিজে fibre cable নয়। Fibre end পরিষ্কার রাখুন এবং **কখনো fibre বা optical port-এর ভেতর তাকাবেন না**। Coaxial cable ও serial interface পুরোনো বা বিশেষ ব্যবহারে দেখা যায়; model ও service অনুযায়ী উপযুক্ত connector ও configuration দরকার।

<!-- IMAGE_PLACEHOLDER: optional photo of Ethernet, console and fibre connectors -->

## ৪. Rack ও patch panel

```text
[ Patch panel ] --- short patch cable --- [ Switch ]
       |                                   |
  structured cable                   uplink / router
       |
  wall outlet --- PC
```

Patch panel হলো structured cable termination-এর সংগঠিত স্থান; এটি নিজে switch নয়। Switch, patch panel, cable manager ও UPS rack-এ থাকলে port label, ventilation, grounding ও power পরিকল্পনা গুরুত্বপূর্ণ। Crimp tool, stripper ও cable tester দিয়ে cable বানানো ও পরীক্ষা করা যায়; actual installation-এ প্রতিষ্ঠানের নিরাপত্তা নিয়ম মেনে প্রশিক্ষিত ব্যক্তির সাহায্য নিন।

## ৫. Packet Tracer lab ও যাচাই

1. একটি PC, 2960 switch ও router বসান। Copper straight-through দিয়ে PC Fa0 → switch Fa0/1 এবং switch Fa0/24 → router GigabitEthernet0/0 যুক্ত করুন। Router model-এ interface নাম আলাদা হলে সেটি ব্যবহার করুন।
2. PC-এর Desktop → IP Configuration-এ IP `192.168.10.10`, mask `255.255.255.0`, gateway `192.168.10.1` দিন।
3. Router CLI-তে নিচের configuration লিখুন (interface নাম topology অনুযায়ী বদলান):

```text
Router> enable
Router# configure terminal
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# ip address 192.168.10.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# end
Router# show ip interface brief
```

4. Interface `up/up` এবং switch port connected কি না পরীক্ষা করুন। PC command prompt-এ `ping 192.168.10.1` চালান। প্রথম ping-এ ARP-এর কারণে timeout হতে পারে; আবার চেষ্টা করুন।

```text
Switch> enable
Switch# show interfaces status
Switch# show mac address-table dynamic
```

**ব্যর্থ হলে:** সঠিক port ও cable, router-এ `no shutdown`, address/mask এবং link indicator দেখুন। বাস্তব hardware-এ device powered কি না, cable tester দিয়ে wire map এবং interface speed/duplex দেখুন। উদাহরণ configuration বাস্তবে প্রয়োগের আগে অনুমতি নিন; simulator এবং device model-এ command ও output ভিন্ন হতে পারে।

## অতিরিক্ত অনুশীলন: link down হলে কোন evidence নেবেন?

আগের PC–switch–router lab-এ প্রথমে কাজ করা baseline-এর port map ও `show ip interface brief`, `show interfaces status`, PC `ipconfig` এবং gateway ping রেকর্ড করুন। তারপর শুধু **বিচ্ছিন্ন simulator copy**-তে router–switch cable খুলে একই command পুনরায় দেখুন। Cable ফিরিয়ে port status ও ping retest করুন; STP/link convergence-এর সময় দিন। এটি simulator observation, বাস্তব cable certification নয়।

| লক্ষণ | প্রথম পরীক্ষা | কী সিদ্ধান্তে সতর্ক থাকবেন |
| --- | --- | --- |
| Router interface `administratively down` | সঠিক interface-এ `show running-config`, অনুমোদিত হলে `no shutdown` | Interface সচল করলেই peer/cable ঠিক হওয়ার নিশ্চয়তা নেই। |
| Interface `down/down` | দুই প্রান্তের power, port, cable এবং link status | শুধু এই output দেখে একটি নির্দিষ্ট cable দোষী বলা যায় না। |
| Link up, ping ব্যর্থ | IP/mask, VLAN, gateway ও policy | সবুজ LED application বা IP connectivity প্রমাণ করে না। |
| Intermittent errors | উপযুক্ত interface counter, speed/duplex ও অনুমোদিত cable test | Counter পুরোনো হতে পারে; সময়সহ baseline ও পরবর্তী মান তুলনা করুন। |

বাস্তব hardware-এ কেবল বা patch cord বিচ্ছিন্ন করার আগে change approval, port label ও impact যাচাই করুন। বিদ্যমান service-এ cable tester বা loopback device অন্ধভাবে লাগাবেন না; optical port/fibre-এ তাকাবেন না। Output ও port naming model অনুযায়ী বদলায়। Packet Tracer-এ এই অতিরিক্ত run এখানে করা হয়নি।

## ৬. নিজেকে যাচাই করুন

<details><summary>১. Hub ও switch-এর মূল পার্থক্য কী?</summary>

Hub signal পুনরাবৃত্তি করে; switch MAC table ব্যবহার করে frame বেছে forward করতে পারে।
</details>

<details><summary>২. দুই প্রান্তে T568B থাকলে cable-এর ধরন কী?</summary>

সাধারণত straight-through।
</details>

<details><summary>৩. Console cable কি Ethernet data cable-এর সমার্থক?</summary>

না; console স্থানীয় management-এর জন্য, যদিও connector দেখতে একই হতে পারে।
</details>

<details><summary>৪. SFP ও fibre cable কি একই জিনিস?</summary>

না; SFP একটি transceiver form factor এবং cable আলাদা মাধ্যম।
</details>

<details><summary>৫. Patch panel কি switch-এর মতো frame forward করে?</summary>

না; এটি cable termination সংগঠিত করে।
</details>

[← আগের অধ্যায়](03-mac-ethernet-arp.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](../02-ipv4-subnetting/05-ipv4-addressing.md)
