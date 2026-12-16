Language: **বাংলা (Default)** | [Switch to English](../../en/course/01-foundations/01-network-basics-topologies.md)

# ০১. নেটওয়ার্কের ভিত্তি ও টপোলজি

**মডিউল:** ০১ — Networking Foundations  
**সময়:** প্রায় ৭০ মিনিট  
**পূর্বশর্ত:** কম্পিউটার ব্যবহারের প্রাথমিক জ্ঞান  
**ল্যাব:** [ছয়টি topology Packet Tracer ফাইল](../../pkt-files/topologies/README.md); প্রথম LAN নিজে তৈরি করুন।

## শেখার লক্ষ্য

- LAN, MAN, WAN ও WLAN এবং node, host, client ও server-এর ভূমিকা ব্যাখ্যা করা।
- Switch ও router-এর কাজ আলাদা করা এবং local ও remote traffic-এর পথ বোঝা।
- Bus, star, ring, mesh, tree ও hybrid topology তুলনা করা।
- Packet Tracer-এ একটি ছোট LAN তৈরি ও যাচাই করা।

## ১. নেটওয়ার্ক কী এবং কেন?

কম্পিউটার নেটওয়ার্ক হলো সংযুক্ত ডিভাইসের একটি ব্যবস্থা যা তথ্য বা সেবা বিনিময় করে। একটি অফিসে কর্মীরা নেটওয়ার্ক দিয়ে ফাইল, printer, application বা internet connection ব্যবহার করতে পারে। এ জন্য device, network interface, সংযোগের মাধ্যম এবং যোগাযোগের নিয়ম বা protocol প্রয়োজন। সংযোগ থাকলেই সব সেবা পাওয়া যাবে না: address, অনুমতি ও service-ও সঠিক হতে হবে।

**Node** হলো নেটওয়ার্কে সংযুক্ত একটি ডিভাইস; **host** সাধারণত address ব্যবহার করে তথ্য পাঠায় বা গ্রহণ করে, যেমন PC বা server। Switch ও router নেটওয়ার্ক পরিচালনার ডিভাইস। **Client** সেবা চায় এবং **server** সেবা দেয়; একই কম্পিউটার পরিস্থিতি অনুযায়ী উভয় ভূমিকা নিতে পারে।

```text
PC-A (client) ---- Switch ---- Server (file service)
                      |
                    Router ---- অন্য network
```

### নেটওয়ার্কের ধরন

| ধরন | অর্থ ও উদাহরণ |
| --- | --- |
| LAN | সীমিত এলাকার network; যেমন একটি অফিস বা computer lab। |
| WLAN | বেতার সংযোগ ব্যবহার করা LAN; যেমন Wi-Fi access point-এ যুক্ত laptop। |
| MAN | শহর বা মহানগর এলাকাজুড়ে সংযোগ; যেমন শহরের কয়েকটি campus। |
| WAN | বড় ভৌগোলিক এলাকায় network যুক্ত করে; যেমন দুই শহরের অফিস সংযোগ। Internet একটি বিশ্বব্যাপী network of networks। |

LAN ও WLAN উভয়েই স্থানীয় network হতে পারে; পার্থক্যটি মূলত access medium-এ। LAN, MAN ও WAN-এর সীমা নির্দিষ্ট দূরত্ব দিয়ে বাধা নয়।

## ২. Switch ও router

একটি switch সাধারণত একই Layer 2 network-এ Ethernet frame পৌঁছে দেয়। এটি incoming frame-এর **source MAC address** ও port শিখে; destination অজানা হলে উপযুক্ত VLAN-এর অন্য port-গুলোতে frame flood করতে পারে। Router destination IP ও routing table দেখে ভিন্ন network-এর মধ্যে packet পাঠায়। Routing ও VLAN পরে বিস্তারিত আসবে।

```text
LAN A: 192.168.10.0/24                   LAN B: 192.168.20.0/24
PC-A .10 -- SW1 -- R1 .1  [router]  .1 -- SW2 -- PC-B .10
```

PC-A একই subnet-এর কোনো host-এ পাঠালে স্থানীয়ভাবে যোগাযোগ করতে পারে। PC-B অন্য subnet-এ থাকলে PC-A তার **default gateway** R1-এর কাছে packet পাঠায়। সফল যোগাযোগের জন্য R1-এর route এবং উত্তর ফেরার পথও দরকার। IP, subnet ও gateway পরবর্তী মডিউলে শিখবেন।

## ৩. টপোলজি: সংযোগের বিন্যাস

Physical topology তার ও device-এর বাস্তব বিন্যাস; logical topology তথ্য কীভাবে প্রবাহিত হয় তা বোঝায়। নিচের চিত্রগুলো ধারণাগত, Packet Tracer run-এর প্রমাণ নয়।

### Bus

```text
PC0       PC1       PC2
 |         |         |
========= backbone =========
```

একটি shared backbone-এ node যুক্ত থাকে। কম cable লাগতে পারে, কিন্তু backbone নষ্ট হলে যোগাযোগে বড় প্রভাব পড়ে এবং shared medium-এ collision হতে পারে। আধুনিক switched Ethernet-এ এ রূপ বিরল।

### Star

```text
       PC0
        |
PC1 -- SW1 -- PC2
        |
       PC3
```

প্রতি endpoint একটি central device-এ আলাদা link দিয়ে যুক্ত। একটি endpoint cable নষ্ট হলেও অন্যগুলো চলতে পারে; central switch নষ্ট হলে তার ওপর নির্ভরশীল সবাই বিচ্ছিন্ন। Nটি endpoint-এর জন্য central switch পর্যন্ত Nটি link লাগে।

### Ring

```text
SW0 ---- SW1
 |        |
SW3 ---- SW2
```

প্রতিটি node তার দুই প্রতিবেশীর সঙ্গে বৃত্তে যুক্ত। একটি সাধারণ single ring-এ link failure যোগাযোগ বাধাগ্রস্ত করতে পারে; redundancy-র ব্যবস্থা থাকলে আচরণ ভিন্ন হতে পারে। আধুনিক Ethernet switch-এর redundant ring-এ loop প্রতিরোধে STP একটি পথ blocking অবস্থায় রাখতে পারে।

### Full mesh

```text
A ------- B
| \     / |
|  \   /  |
|   \ /   |
|   / \   |
|  /   \  |
C ------- D
```

প্রতিটি node অন্য প্রতিটি node-এর সঙ্গে সরাসরি যুক্ত। বিকল্প পথ বাড়ে, কিন্তু cable ও port-এর খরচ বাড়ে। Nটি node-এর full mesh-এ link সংখ্যা `N × (N − 1) / 2`; চারটি node-এ ছয়টি link। Partial mesh-এ সব সম্ভাব্য link থাকে না।

### Tree ও hybrid

```text
             Core
            /    \
       Access-1  Access-2
        /  \       /  \
       PC  PC     PC  PC
```

Tree বা hierarchical topology-তে সংযোগ বিভিন্ন স্তরে সাজানো হয়। উপরের কোনো shared device বা link নষ্ট হলে তার নিচের একাধিক অংশ প্রভাবিত হতে পারে। Hybrid topology হলো একাধিক topology-র সমন্বয়; যেমন কয়েকটি star LAN একাধিক সংযোগ দিয়ে যুক্ত করা। প্রকৃত ফল নির্ভর করে নকশা ও redundancy-র ওপর।

<!-- IMAGE_PLACEHOLDER: optional photo of real switch ports and cables -->

## ৪. হাতে-কলমে: প্রথম LAN

**সরঞ্জাম:** Packet Tracer-এ একটি 2960 switch ও তিনটি PC। কাজটি এক subnet-এর, তাই router প্রয়োজন নেই।

| ডিভাইস | সংযোগ | IPv4 address | Mask |
| --- | --- | --- | --- |
| PC0 | FastEthernet0 → SW1 Fa0/1 | 192.168.10.10 | 255.255.255.0 |
| PC1 | FastEthernet0 → SW1 Fa0/2 | 192.168.10.11 | 255.255.255.0 |
| PC2 | FastEthernet0 → SW1 Fa0/3 | 192.168.10.12 | 255.255.255.0 |

1. উপরের মতো device বসিয়ে copper straight-through cable দিয়ে যুক্ত করুন। Link indicator সবুজ হওয়ার জন্য অপেক্ষা করুন।
2. প্রতিটি PC-তে **Desktop → IP Configuration** খুলে টেবিল অনুযায়ী address ও mask দিন। এই local-only lab-এ gateway খালি রাখতে পারেন।
3. PC0-এর **Desktop → Command Prompt** থেকে `ipconfig` এবং `ping 192.168.10.11` চালান। এরপর PC2-তে ping দিন। প্রথম ping-এ ARP resolution-এর কারণে প্রথম packet timeout হতে পারে; আবার চেষ্টা করুন।
4. Switch-এর CLI-তে Enter চাপুন এবং নিচের read-only command চালান:

```text
Switch> enable
Switch# show interfaces status
Switch# show mac address-table dynamic
```

`show interfaces status`-এ ব্যবহৃত port-গুলো connected এবং একই VLAN-এ আছে কি না দেখুন। Ping-এর পরে dynamic MAC table-এ সক্রিয় PC-র MAC ও তার port দেখা যেতে পারে। Simulator model/version অনুযায়ী output আলাদা হতে পারে। এগুলো IOS verification command; PC-এর `ping` ও `ipconfig` switch CLI-তে চালাবেন না। এই প্রথম lab-এ switch configuration বদলানো দরকার নেই।

### Packet flow ও troubleshooting

PC0 প্রথমে destination-এর MAC না জানলে ARP দিয়ে তা খোঁজে। Switch source MAC শিখে এবং frame সঠিক port-এ পাঠানোর চেষ্টা করে; PC1-এর reply আবার একই পথ দিয়ে ফেরে। Simulation mode-এ ARP ও ICMP filter করে **Capture/Forward** দিয়ে ধাপগুলো দেখুন।

Ping ব্যর্থ হলে cable ও port status, একই VLAN, unique IP, সঠিক mask এবং PC সঠিকভাবে চালু আছে কি না যাচাই করুন। প্রথমে local সমস্যা ঠিক করুন; router যোগ করে ভুল ঢাকবেন না। MAC table খালি থাকলে আগে traffic তৈরি করে আবার দেখুন।

### আরও topology অনুশীলন

[Topology lab files](../../pkt-files/topologies/README.md)-এ bus, star, ring, mesh, tree ও hybrid-এর `.pkt` ফাইল রয়েছে। প্রতিটি খুলে device ও link গণনা করুন, Simulation mode-এ packet দেখুন, তারপর একটি link বিচ্ছিন্ন করে ফল তুলনা করুন। ফাইলের প্রকৃত device ও simulator behavior পরীক্ষা করে নিন; diagram দেখে ফল অনুমান করবেন না।

## অতিরিক্ত অনুশীলন: topology ও failure domain তুলনা

একটি বিচ্ছিন্ন simulator-এ দুটি আলাদা project তৈরি করুন বা [topology lab files](../../pkt-files/topologies/README.md) খুলে আগে বাস্তব port ও addressing দেখুন।

1. **Star:** একটি switch ও তিনটি PC; একই VLAN ও `192.168.10.0/24`-এ তিনটি অনন্য host address দিন। প্রথমে PC0 ↔ PC1 ও PC1 ↔ PC2 ping রেকর্ড করুন। শুধু PC0-এর cable বিচ্ছিন্ন করে উভয় test পুনরায় চালান: PC0-এর link হারালেও PC1 ↔ PC2 সাধারণত চলতে পারে। Cable ফিরিয়ে পুনরায় পরীক্ষা করুন।
2. **Switch mesh:** চারটি switch-এর প্রতিটি জোড়ার মধ্যে একটি link থাকলে মোট `4 × 3 / 2 = 6`টি physical link। তিনটি PC পৃথক switch-এ একই VLAN/subnet-এ যুক্ত করুন। STP convergence-এর পর `show spanning-tree` ও ping রেকর্ড করুন। একটি **forwarding** inter-switch link disconnect করে convergence-এর পর পুনরায় state ও ping দেখুন; আগে blocking link খুললে traffic path বদলাতেই হবে এমন নয়। Link ফিরিয়ে আবার test করুন।
3. প্রতিটি project-এ device, port, link সংখ্যা, baseline, বিচ্ছিন্ন link, convergence ও actual ফল লিখুন। Physical alternate cable থাকলেই সব link একসঙ্গে forward করবে বা কোনো packet loss হবে না—এমন দাবি নয়। Loop শুধু বিচ্ছিন্ন lab-এ তৈরি করুন; production-এ নয়। Packet Tracer-এ এই run এখানে করা হয়নি।

## ৫. নিজেকে যাচাই করুন

<details><summary>১. একই subnet-এর দুটি PC কি একটি switch দিয়ে router ছাড়া ping করতে পারে?</summary>

হ্যাঁ, সঠিক address, mask, VLAN ও link থাকলে local যোগাযোগে router লাগে না।
</details>

<details><summary>২. Client ও server কি সব সময় আলাদা hardware?</summary>

না। এগুলো সেবার ভূমিকা; একটি কম্পিউটার উভয় ভূমিকা পালন করতে পারে।
</details>

<details><summary>৩. চারটি node-এর full mesh-এ কতটি link?</summary>

`4 × 3 / 2 = 6`টি।
</details>

<details><summary>৪. Star topology-তে একটি PC-এর cable এবং central switch নষ্ট হওয়ার প্রভাব কীভাবে আলাদা?</summary>

একটি PC-এর cable বিচ্ছিন্ন হলে সাধারণত শুধু সেটি প্রভাবিত হয়; central switch নষ্ট হলে সেটির সঙ্গে সংযুক্ত সব device বিচ্ছিন্ন হতে পারে।
</details>

<details><summary>৫. অন্য subnet-এ packet পাঠাতে host কাকে ব্যবহার করে?</summary>

সাধারণত তার configured default gateway-কে; gateway-তেও destination ও ফেরার উপযুক্ত পথ থাকতে হবে।
</details>

[কোর্স সূচি](../README.md) · [পরের অধ্যায় →](02-osi-tcp-ip.md)
