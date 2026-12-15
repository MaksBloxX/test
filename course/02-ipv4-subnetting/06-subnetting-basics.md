Language: **বাংলা (Default)** | [Switch to English](../../en/course/02-ipv4-subnetting/06-subnetting-basics.md)

# ০৬. Subnetting Basics

**মডিউল:** ০২ — IPv4 ও Subnetting  
**সময়:** প্রায় ৯০ মিনিট  
**পূর্বশর্ত:** [IPv4 Addressing](05-ipv4-addressing.md)  
**ল্যাব:** [Subnet tester Packet Tracer file](../../pkt-files/practice/ip-subnet-tester.pkt) বা নিচের topology নিজে তৈরি করুন।

## শেখার লক্ষ্য

- Prefix, borrowed bit, block size ও usable host হিসাব করা।
- একটি `/24`-কে চারটি `/26` subnet-এ ভাগ করা।
- Network, broadcast ও host range নির্ণয় করা।
- Mask পরিবর্তন ও subnet-এর মধ্যে router-এর ভূমিকা পরীক্ষা করা।

## ১. কেন ও কীভাবে subnetting?

একটি বড় IPv4 network-কে ছোট network-এ ভাগ করাই subnetting। এতে আলাদা broadcast domain পরিকল্পনা, address allocation ও policy তৈরি সহজ হয়। Prefix বাড়ালে host অংশের bit কমে। মূল prefix থেকে `b` bit ধার করলে সমান আকারের `2^b`টি subnet হয়। সাধারণ `/0`–`/30` subnet-এ `h = 32 − prefix` host bit থাকলে usable host `2^h − 2`।

ব্যতিক্রম: `/31` point-to-point link-এ RFC 3021 অনুযায়ী দুই address-ই ব্যবহার হতে পারে; `/32` একটি একক host address বা route। এগুলোতে সাধারণ network/broadcast বিয়োগের নিয়ম প্রয়োগ করবেন না।

## ২. /24 থেকে /26

`/24 → /26`-এ ২ bit ধার, অর্থাৎ চারটি subnet। `/26` mask `255.255.255.192`; চতুর্থ octet-এ block size `256 − 192 = 64`। ৬টি host bit থাকায় সাধারণ subnet-প্রতি `2^6 − 2 = 62` usable host।

```text
192.168.10.0/24
  |-- 192.168.10.0/26      .0   through .63
  |-- 192.168.10.64/26     .64  through .127
  |-- 192.168.10.128/26    .128 through .191
  `-- 192.168.10.192/26    .192 through .255
```

| Network | Usable host range | Broadcast |
| --- | --- | --- |
| `192.168.10.0/26` | `.1–.62` | `.63` |
| `192.168.10.64/26` | `.65–.126` | `.127` |
| `192.168.10.128/26` | `.129–.190` | `.191` |
| `192.168.10.192/26` | `.193–.254` | `.255` |

**উদাহরণ:** `192.168.10.75/26` হলো `.64–.127` block-এ; network `.64`, broadcast `.127`, host range `.65–.126`। Block size shortcut প্রাসঙ্গিক mask octet-এ ব্যবহার করুন; পুরো mask-এর ধারাবাহিক ১-bit ও prefix বুঝে নিলে ভুল কমে।

## ৩. Lab: এক switch-এ দুই subnet

চারটি PC একটি switch-এ যুক্ত করুন; প্রত্যেকের mask `255.255.255.192`। PC-A `.10`, PC-B `.20`, PC-C `.70`, PC-D `.80` (সবগুলোর prefix `192.168.10`)। Gateway এখন খালি রাখুন।

```text
A .10/26 --+                         +-- C .70/26
B .20/26 --+---- SW1 (একই VLAN) -----+-- D .80/26
             প্রথম /26       দ্বিতীয় /26
```

1. PC-A থেকে `ping 192.168.10.20` এবং `ping 192.168.10.70` চালান। প্রথমটি local subnet-এ সফল হওয়া উচিত; দ্বিতীয়টির জন্য gateway নেই। একই VLAN মানেই একই IP subnet নয়।
2. চারটি PC-র mask সাময়িকভাবে `255.255.255.0` করলে একই `/24`-এর অংশ হিসেবে তারা একে অপরকে local মনে করবে। Ping পুনরায় পরীক্ষা করুন। একসঙ্গে সব mask বদলান; অসম mask বিভ্রান্তিকর ও asymmetric ফল দিতে পারে। এরপর `/26` ফিরিয়ে দিন।
3. `.0` ও `.63` প্রথম subnet-এর network ও broadcast; বাস্তব host-এ assign করবেন না। Simulator এগুলো প্রত্যাখ্যান করে কি না version অনুযায়ী যাচাই করুন।
4. দুই `/26` যুক্ত করতে router-এর দুটি পৃথক Ethernet interface এবং দুটি পৃথক switch বা VLAN ব্যবহার করুন। প্রথম LAN-এ router G0/0 `192.168.10.1/26`, দ্বিতীয় LAN-এ G0/1 `192.168.10.65/26` দিন; host gateway যথাক্রমে `.1` ও `.65` করুন। Interface নাম model অনুযায়ী বদলান।

```text
Router> enable
Router# configure terminal
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# ip address 192.168.10.1 255.255.255.192
Router(config-if)# no shutdown
Router(config-if)# exit
Router(config)# interface gigabitEthernet 0/1
Router(config-if)# ip address 192.168.10.65 255.255.255.192
Router(config-if)# no shutdown
Router(config-if)# end
Router# show ip interface brief
Router# show ip route
```

দুই interface `up/up` ও routing table-এ দুটি connected network প্রত্যাশিত। A থেকে C-তে ping করুন; প্রথম packet ARP-এর জন্য timeout হতে পারে। ব্যর্থ হলে cable, interface state, subnet mask, unique address, PC gateway ও পৃথক Layer 2 segment দেখুন।

Python 3 দিয়ে হিসাব মিলাতে পারেন: `python3 scripts/subnet_calculator.py 192.168.10.75/26`। Calculator-এর ফল বাস্তব Packet Tracer execution নয়।

## ৪. কুইজ

<details><summary>১. /24 থেকে /26-এ কতটি সমান subnet?</summary>

চারটি; দুটি bit ধার করা হয়েছে।
</details>
<details><summary>২. /26-এর সাধারণ usable host কত?</summary>

৬২টি।
</details>
<details><summary>৩. 192.168.10.75/26-এর network কী?</summary>

`192.168.10.64/26`।
</details>
<details><summary>৪. একই VLAN-এ আলাদা subnet কি router ছাড়া কথা বলবে?</summary>

সঠিকভাবে configured host সাধারণত অন্য subnet-এর জন্য gateway ব্যবহার করে; routing ছাড়া স্বাভাবিক যোগাযোগ হবে না।
</details>
<details><summary>৫. /31-এ কি সর্বদা দুটি address বাদ যায়?</summary>

না; point-to-point link-এ RFC 3021 অনুযায়ী উভয় address ব্যবহার হতে পারে।
</details>

[← আগের অধ্যায়](05-ipv4-addressing.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](07-vlsm-subnetting.md)
