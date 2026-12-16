Language: **বাংলা (Default)** | [Switch to English](../../en/course/02-ipv4-subnetting/07-vlsm-subnetting.md)

# ০৭. VLSM: প্রয়োজন অনুযায়ী Subnet পরিকল্পনা

**মডিউল:** ০২ — IPv4 ও Subnetting  
**সময়:** প্রায় ৯০ মিনিট  
**পূর্বশর্ত:** [Subnetting Basics](06-subnetting-basics.md)  
**ল্যাব:** Packet Tracer-এ নিচের topology নিজে তৈরি করুন।

## শেখার লক্ষ্য

- VLSM ও সমান আকারের subnet-এর পার্থক্য ব্যাখ্যা করা।
- Host চাহিদা অনুযায়ী prefix বেছে address allocation করা।
- Subnet overlap, network, broadcast ও gateway যাচাই করা।
- দুটি ভিন্ন আকারের subnet router দিয়ে যুক্ত করে পরীক্ষা করা।

## ১. VLSM কী?

**Variable Length Subnet Mask (VLSM)** দিয়ে একই বরাদ্দ address block-এর ভেতরে ভিন্ন prefix length-এর subnet তৈরি করা যায়। একটি বিভাগে ৫০টি host এবং অন্যটিতে ১০টি host হলে উভয়ের জন্য সমান বড় subnet বরাদ্দ করা বাধ্যতামূলক নয়। প্রতিটি subnet অবশ্যই parent block-এর ভেতরে, সঠিক network boundary-তে এবং অন্য subnet-এর সঙ্গে overlap ছাড়া থাকতে হবে।

সাধারণ subnet-এর জন্য সবচেয়ে ছোট `h` বেছে নিন যার `2^h − 2` চাহিদা পূরণ করে, তারপর prefix `32 − h`। Gateway, printer, server ও ভবিষ্যৎ বৃদ্ধির জন্য প্রয়োজনীয় address-ও চাহিদায় ধরুন। `/31` point-to-point ও `/32`-এর বিশেষ ব্যবহার আছে; সাধারণ host সূত্র সেখানে সরাসরি প্রযোজ্য নয়।

| Prefix | Mask | মোট address | সাধারণ usable host |
| --- | --- | --- | --- |
| `/25` | `255.255.255.128` | 128 | 126 |
| `/26` | `255.255.255.192` | 64 | 62 |
| `/27` | `255.255.255.224` | 32 | 30 |
| `/28` | `255.255.255.240` | 16 | 14 |
| `/29` | `255.255.255.248` | 8 | 6 |
| `/30` | `255.255.255.252` | 4 | 2 |

## ২. পূর্ণ উদাহরণ

Parent block `192.168.10.0/24` থেকে মোট usable address-এর চাহিদা: অফিস ৫০, ল্যাব ২৫, ব্যবস্থাপনা ১০ এবং router-to-router link ২। প্রতিটি host সংখ্যায় gateway-সহ সব interface ধরা হয়েছে। বড় থেকে ছোট সাজিয়ে পরবর্তী বৈধ boundary-তে বরাদ্দ করুন।

1. **৫০:** `/26`-এ ৬২ usable; `.0–.63` বরাদ্দ।
2. **২৫:** `/27`-এ ৩০ usable; পরের boundary `.64`, তাই `.64–.95`।
3. **১০:** `/28`-এ ১৪ usable; পরের boundary `.96`, তাই `.96–.111`।
4. **২:** প্রচলিত `/30`-এ ২ usable; পরের boundary `.112`, তাই `.112–.115`।

```text
192.168.10.0/24
  .0   ├── Office      /26  .0   ... .63
  .64  ├── Lab         /27  .64  ... .95
  .96  ├── Management  /28  .96  ... .111
  .112 ├── WAN         /30  .112 ... .115
  .116 └── অব্যবহৃত address (ভবিষ্যৎ পরিকল্পনার জন্য)
```

| কাজ | Network / prefix | Usable range | Broadcast | উদাহরণ gateway |
| --- | --- | --- | --- | --- |
| Office | `192.168.10.0/26` | `.1–.62` | `.63` | `.1` |
| Lab | `192.168.10.64/27` | `.65–.94` | `.95` | `.65` |
| Management | `192.168.10.96/28` | `.97–.110` | `.111` | `.97` |
| WAN | `192.168.10.112/30` | `.113–.114` | `.115` | প্রযোজ্য নয় |

Gateway address ওই subnet-এর usable address-এর একটি; আলাদা করে capacity-এর বাইরে নয়। WAN-এ দুটি router interface-এর জন্য `.113` ও `.114` ব্যবহার করা যায়। বাকি `.116–.255` একটিমাত্র subnet নয়; পরবর্তী allocation-এর prefix অনুযায়ী নতুন boundary নির্ধারণ করতে হবে।

## ৩. ধাপে ধাপে Packet Tracer lab

এই ছোট lab-এ উপরের Office ও Lab subnet ব্যবহার করুন। একটি router-এর দুটি Ethernet interface, দুটি switch ও দুটি PC নিন। পৃথক Layer 2 segment রাখুন। Router model অনুযায়ী G0/0 ও G0/1-এর নাম মিলিয়ে নিন।

```text
PC-A .10/26 -- SW1 -- R1 G0/0 .1
                       R1 G0/1 .65 -- SW2 -- PC-B .70/27
```

| Device | Address / mask | Gateway |
| --- | --- | --- |
| PC-A | `192.168.10.10 / 255.255.255.192` | `192.168.10.1` |
| R1 G0/0 | `192.168.10.1 / 255.255.255.192` | — |
| R1 G0/1 | `192.168.10.65 / 255.255.255.224` | — |
| PC-B | `192.168.10.70 / 255.255.255.224` | `192.168.10.65` |

PC-তে Desktop → IP Configuration-এ address দিন। Router CLI-তে:

```text
Router> enable
Router# configure terminal
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# ip address 192.168.10.1 255.255.255.192
Router(config-if)# no shutdown
Router(config-if)# exit
Router(config)# interface gigabitEthernet 0/1
Router(config-if)# ip address 192.168.10.65 255.255.255.224
Router(config-if)# no shutdown
Router(config-if)# end
Router# show ip interface brief
Router# show ip route
```

দুটি interface `up/up` এবং routing table-এ `192.168.10.0/26` ও `192.168.10.64/27` connected route প্রত্যাশিত। PC-A থেকে `ping 192.168.10.70` এবং PC-B থেকে `ping 192.168.10.10` চালান। প্রথম packet ARP-এর কারণে timeout হতে পারে। দুটি সরাসরি সংযুক্ত network-এর জন্য এই topology-তে static route প্রয়োজন নেই।

**ব্যর্থ হলে:** Mask ও gateway table-এর সঙ্গে মেলে কি না, interface `no shutdown` ও cable status দেখুন। Router-এ overlapping subnet দিলে configuration প্রত্যাখ্যাত হতে পারে। Simulator-এর model/version অনুযায়ী output আলাদা হতে পারে।

## ৪. Calculator দিয়ে যাচাই

নিজে হিসাব করার পরে Python 3 দিয়ে মিলিয়ে নিন:

```text
python3 scripts/subnet_calculator.py --vlsm 192.168.10.0/24 --departments "Office:50,Lab:25,Management:10,WAN:2"
```

Calculator IP plan যাচাই করতে সাহায্য করে; এটি router configure করে না বা Packet Tracer lab সফল হওয়ার প্রমাণ নয়।

## অতিরিক্ত অনুশীলন: পাঁচ subnet-এর VLSM plan

`172.16.4.0/24` থেকে মোট usable interface চাহিদা যথাক্রমে 100, 50, 20, 10 ও WAN-এ 2। প্রতিটি গণনায় gateway interface অন্তর্ভুক্ত; নতুন subnet-কে আগেরটির শেষে নয়, **নিজস্ব বৈধ boundary**-তে বসান। একটি সম্ভাব্য বড়-থেকে-ছোট plan:

| কাজ | প্রয়োজন | Network / prefix | Usable | Broadcast |
| --- | --- | --- | --- | --- |
| Office | 100 | `172.16.4.0/25` | `.1–.126` | `.127` |
| Lab | 50 | `172.16.4.128/26` | `.129–.190` | `.191` |
| Staff | 20 | `172.16.4.192/27` | `.193–.222` | `.223` |
| Management | 10 | `172.16.4.224/28` | `.225–.238` | `.239` |
| WAN | 2 | `172.16.4.240/30` | `.241–.242` | `.243` |

Office gateway `.1`, Lab gateway `.129`, Staff `.193`, Management `.225` হতে পারে; WAN-এ `.241` ও `.242` দুই router interface। এগুলো উদাহরণ, একমাত্র বৈধ পছন্দ নয়। প্রতিটি subnet parent `/24`-এর ভেতরে, পরস্পর overlap করে না, প্রতিটির capacity যথেষ্ট—আলাদাভাবে যাচাই করুন। `.244–.255` অবশিষ্ট, কিন্তু সেটি **একটি নির্দিষ্ট CIDR subnet নয়**। সব অবশিষ্ট IP একসঙ্গে নতুন /28 ধরে নেওয়া যাবে না: তার পরবর্তী boundary `.240` ইতিমধ্যে ব্যবহৃত।

Terminal-এ উপরের plan calculator-এর সঙ্গে মিলান:

```text
python3 tools/subnet_calculator.py --vlsm 172.16.4.0/24 --departments "Office:100,Lab:50,Staff:20,Management:10,WAN:2"
```

আলাদা lab-এ এই plan বাস্তবায়ন করলে প্রতি LAN-এর উপযুক্ত mask ও gateway, WAN-এর `/30`, দুই router-এর forward ও return route এবং প্রতিটি দিকের ping যাচাই করুন। এই হিসাব simulator run বা routing-এর প্রমাণ নয়।

## ৫. কুইজ

<details><summary>১. ২৫টি usable address-এর জন্য কোন সাধারণ subnet যথেষ্ট?</summary>

`/27`-এ ৩০ usable address পাওয়া যায়।
</details>
<details><summary>২. উদাহরণে 192.168.10.70 কোন subnet-এ?</summary>

`192.168.10.64/27`।
</details>
<details><summary>৩. 192.168.10.96/28-এর broadcast কী?</summary>

`192.168.10.111`।
</details>
<details><summary>৪. Gateway কি usable host capacity-এর অতিরিক্ত?</summary>

না; gateway interface একটি usable address ব্যবহার করে।
</details>
<details><summary>৫. বড় subnet আগে বরাদ্দ করা কেন সুবিধাজনক?</summary>

সঠিক boundary ও পর্যাপ্ত contiguous জায়গা বাছাই সহজ হয় এবং fragmentation কমানো যায়।
</details>

[← আগের অধ্যায়](06-subnetting-basics.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](../03-cli-core-services/08-router-cli-basics.md)
