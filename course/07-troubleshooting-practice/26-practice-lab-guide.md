Language: **বাংলা (Default)** | [Switch to English](../../en/course/07-troubleshooting-practice/26-practice-lab-guide.md)

# ২৬. Practice Lab Guide

**মডিউল:** ০৭ — Troubleshooting ও Practice  
**সময়:** নিজের গতিতে; প্রথম guided lab প্রায় ৩০ মিনিট  
**পূর্বশর্ত:** [Troubleshooting পদ্ধতি](25-troubleshooting-methodology.md) ও সংশ্লিষ্ট বিষয়ের অধ্যায়  
**ল্যাব ফাইল:** প্রতিটি task নিজে তৈরি করে `.pkt` save করুন; এই তালিকার জন্য একটি সম্পূর্ণ প্রস্তুত `.pkt` দাবি করা হচ্ছে না।

## শেখার লক্ষ্য

- Requirements থেকে topology, address ও port plan তৈরি করা।
- Guided lab সমাধান দেখার আগে নিজে চেষ্টা করা।
- একই পদ্ধতিতে কঠিন ও স্বাধীন task সম্পন্ন করা।
- `show`, `ping` ও service test দিয়ে ফল নথিবদ্ধ করা।

## ১. অনুশীলনের নিয়ম

প্রতিটি task-এর জন্য প্রথমে চাহিদা ও প্রত্যাশিত traffic লিখুন। তারপর port/IP table তৈরি, configuration, verification ও troubleshooting করুন। আলাদা নামে Packet Tracer file save করুন। কোনো simulator run না করে expected result-কে actual result হিসেবে লিখবেন না।

```text
Requirements -> Diagram + IP/port plan -> Build -> Test -> Fix -> Record
                       |                                  |
                       `-- প্রয়োজনে lesson দেখুন ---------'
```

## ২. Guided starter: LAN ও gateway

**লক্ষ্য:** একটি router, একটি switch ও দুই PC দিয়ে LAN তৈরি; PC0 ↔ PC1 ও PC → gateway ping।

| Device | Address / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.1.1 / 255.255.255.0` | — |
| PC0 | `192.168.1.2 / 255.255.255.0` | `192.168.1.1` |
| PC1 | `192.168.1.3 / 255.255.255.0` | `192.168.1.1` |

PC0 ও PC1 switch-এর access port-এ, R1 G0/0 switch-এর অন্য port-এ যুক্ত করুন। Model অনুযায়ী interface ও cable মিলিয়ে PC-র **Desktop → IP Configuration**-এ table-এর মান দিন। প্রথমে নিজে router configure করুন; প্রয়োজন হলে সমাধান খুলুন।

<details><summary>Router solution দেখুন</summary>

Router CLI-এর user EXEC থেকে:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.1.1 255.255.255.0
no shutdown
end
copy running-config startup-config
```

Save prompt এলে default filename গ্রহণ করুন।
</details>

Router-এ `show ip interface brief` চালিয়ে G0/0 `up/up` এবং PC0 থেকে `ping 192.168.1.1`, `ping 192.168.1.3` পরীক্ষা করুন। প্রথম packet ARP-এর জন্য timeout হলে আবার চেষ্টা করুন। PC0 → PC1 একই subnet-এর যোগাযোগে router প্রয়োজন হয় না; gateway ping router interface আলাদাভাবে পরীক্ষা করে। সমস্যা হলে cable, mask, duplicate IP, switch port এবং router `no shutdown` দেখুন।

## ৩. Guided practice: ১০টি ধাপ

প্রথম ছয়টি মৌলিক, শেষ চারটি সমন্বিত। প্রতিটিতে নিজস্ব address/port plan ও verification evidence লিখুন।

| # | Task | যাচাই |
| --- | --- | --- |
| 1 | Basic LAN ও ping: উপরের starter lab। | Interface up, PC ↔ PC ও gateway ping। |
| 2 | দুটি router ও পৃথক LAN-এ static route এবং return route। | দুই router-এ `show ip route`, দুই দিকের ping। |
| 3 | Router DHCP pool, exclusions ও দুই client। | `show ip dhcp binding`, client IP/mask/gateway। |
| 4 | দুই VLAN তৈরি করে access port ভাগ করুন। | `show vlan brief`; একই VLAN চলে, routing ছাড়া ভিন্ন VLAN চলে না। |
| 5 | Server-এ DNS A record ও HTTP page। | Server IP ও name দিয়ে আলাদাভাবে test। |
| 6 | দুই switch-এর মধ্যে VLAN trunk। | উভয় প্রান্তে `show interfaces trunk`, একই VLAN-এর end-to-end ping। |
| 7 | Router-on-a-stick দিয়ে দুটি VLAN-এর gateway। | Subinterface/tag, gateway ও inter-VLAN ping। |
| 8 | Access port security ও lab-only violation। | Secure MAC, violation counter ও অনুমোদিত recovery। |
| 9 | LACP EtherChannel ও STP root পরীক্ষা। | `show etherchannel summary`, `show spanning-tree`; link failure-এর পর অবস্থা। |
| 10 | Mini office: VLAN, routing, DHCP ও server একত্র। | প্রতিটি VLAN, gateway, lease ও service test। |

প্রতিটি বিষয়ে আগে মূল পাঠের lab ব্যবহার করুন। দশটি task-এর পুরোনো পূর্ণ IP table, hint ও solution এখনও [guided practice source](../../lessons/10-practice-lab.md)-এ আছে; migration চলাকালে এগুলো সংরক্ষিত।

## ৪. স্বাধীন practice: ২০টি task

সমাধান আগে না দেখে নিজের plan ও test তৈরি করুন। এখানে প্রতিটি task-এর মূল চাহিদা দেওয়া হলো; বিস্তারিত নির্দেশ [মূল practice list](../../lessons/11-practice-list.md)-এ আছে। Fault ও loop শুধু বিচ্ছিন্ন lab-এ তৈরি করুন।

### Basic

1. Router, switch ও দুই PC দিয়ে `10.0.0.0/8` LAN; PC-to-PC ping।
2. Router hostname `LAB-R1`, G0/0 `172.16.0.1/16`; configuration save ও যাচাই।
3. দুই router: WAN `192.168.100.0/30`, LAN `172.16.1.0/24` ও `172.16.2.0/24`; static route ও return ping।
4. `200.20.20.0/24`-এ DHCP pool `TEST`; `.1–.20` বাদ দিয়ে lease পরীক্ষা। এটি শুধু isolated lab address plan, বাস্তব public network নয়।
5. VLAN 30 `BAN`, VLAN 40 `ENG`, প্রতি VLAN-এ দুই PC; একই VLAN connectivity ও cross-VLAN isolation।
6. `show` command দিয়ে interface, route, VLAN ও configuration-এর প্রয়োজনীয় অংশ লিখুন।
7. Fa0/1-এ port security দিয়ে একটি PC অনুমোদন; lab-only violation ও নিরাপদ recovery পরীক্ষা।

### Intermediate

8. দুই switch trunk; একই VLAN-এর PC দুই প্রান্তে; trunk ও ping যাচাই।
9. VLAN 50 `192.168.50.0/24` এবং VLAN 60 `192.168.60.0/24`-এ router-on-a-stick; দুই দিকের ping ও observed TTL নথিবদ্ধ।
10. DNS/HTTP server `192.168.50.100` ও নাম `www.lab.local`; DNS ছাড়া ও DNS সহ client behavior তুলনা।
11. তিন switch-এ isolated loop; STP state দেখুন, তৃতীয় switch-কে root নির্বাচন করানোর পরে পরিবর্তন তুলনা করুন।
12. দুই switch-এ দুই-link LACP EtherChannel; bundle status দেখুন, একটি link বিচ্ছিন্ন করে ping পরীক্ষা।
13. Router DHCP-তে DNS option; client-এ IP ও DNS প্রাপ্তি যাচাই।

### Integrated ও exam practice

14. দুটি VLAN ও দুটি router-এ inter-VLAN এবং static routing; প্রথমে সম্পূর্ণ address ও return-path plan আঁকুন।
15. ভিন্ন subnet-এর DHCP server থেকে client lease; client-facing gateway-তে relay প্রয়োজন কি না যাচাই।
16. দুই বিভাগ, প্রতি বিভাগে দুই PC, static-IP printer ও web server-এর অফিস নকশা; প্রতিটি বিভাগের access পরীক্ষা।
17. ইচ্ছাকৃত তিনটি পৃথক fault তৈরি ও একটি করে শনাক্ত: interface shutdown, ভুল gateway, missing return route।
18. ৪৫ মিনিটে দুই VLAN, inter-VLAN, DHCP, DNS ও HTTP তৈরি; সময় ও ফল লিখুন।
19. Task 18-এ VLAN 70 যোগ করে আগের service-গুলো নতুন VLAN থেকেও পরীক্ষা করুন।
20. পরে configuration পড়ে প্রতিটি গুরুত্বপূর্ণ command-এর ভূমিকা ব্যাখ্যা করুন; না বুঝলে পুনরায় lab করুন।

## ৫. Practice scorecard

প্রতি task-এর জন্য লিখুন: topology ও file name; address/port plan; শুরু ও শেষ সময়; প্রত্যাশিত ও প্রকৃত `show`/ping/service ফল; fault, কারণ ও correction। Ping pass হলেও DNS, HTTP বা port-security violation আলাদাভাবে test করুন।

## ৬. কুইজ

<details><summary>১. Configuration শুরুর আগে কী লিখবেন?</summary>

Requirements, topology এবং IP/port plan।
</details>
<details><summary>২. Same-subnet ping-এ router কি সবসময় দরকার?</summary>

না; সঠিক local Layer 2 ও addressing থাকলে নয়।
</details>
<details><summary>৩. DHCP lease কোন command-এ দেখা যায়?</summary>

DHCP router-এ `show ip dhcp binding`; switch snooping binding আলাদা।
</details>
<details><summary>৪. Static routing-এ return route কেন পরীক্ষা করবেন?</summary>

Request পৌঁছালেও reply ফেরার পথ না থাকলে যোগাযোগ ব্যর্থ।
</details>
<details><summary>৫. Ping সফল হলে HTTP-ও সফল প্রমাণ হয় কি?</summary>

না; HTTP service ও browser test আলাদাভাবে যাচাই করতে হয়।
</details>

[← আগের অধ্যায়](25-troubleshooting-methodology.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](27-broken-labs-challenge.md)
