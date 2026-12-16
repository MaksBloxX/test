Language: **বাংলা (Default)** | [Switch to English](../../en/course/01-foundations/03-mac-ethernet-arp.md)

# ০৩. MAC Address, Ethernet ও ARP

**মডিউল:** ০১ — Networking Foundations  
**সময়:** প্রায় ৭০ মিনিট  
**পূর্বশর্ত:** [OSI ও TCP/IP](02-osi-tcp-ip.md)  
**ল্যাব:** নিচের topology নিজে Packet Tracer-এ তৈরি করুন।

## শেখার লক্ষ্য

- MAC address ও IP address-এর ভূমিকা আলাদা করা।
- Ethernet frame ও switch-এর MAC শেখার প্রক্রিয়া ব্যাখ্যা করা।
- IPv4 ARP request ও reply অনুসরণ করা।
- MAC table ও ARP cache দিয়ে local যোগাযোগ যাচাই করা।

## ১. MAC address

Ethernet interface-এর MAC address সাধারণত ৪৮ bit, hexadecimal-এ ছয়টি octet হিসেবে লেখা হয়, যেমন `00:11:22:33:44:55`। অনেক address-এ প্রথম অংশ নির্মাতার সংগঠন শনাক্তকারী OUI-এর সঙ্গে সম্পর্কিত; তবে locally administered address ও পরিবর্তনযোগ্য MAC-ও আছে, তাই এটিকে সবসময় স্থায়ী পরিচয় ভাববেন না।

**Unicast** একটি destination interface-কে, **broadcast** local broadcast domain-এর সবাইকে এবং **multicast** একটি group-কে উদ্দেশ্য করে। Ethernet broadcast MAC হলো `ff:ff:ff:ff:ff:ff`। একটি switch frame-এর local delivery-তে MAC ব্যবহার করে; IP address দিয়ে network ও host শনাক্ত করে routing করা হয়।

## ২. Ethernet frame ও switch

```text
[Destination MAC | Source MAC | EtherType | Payload | FCS]
                       Ethernet frame (সরলীকৃত)
```

EtherType সাধারণত payload-এর protocol বোঝায়, যেমন IPv4 বা ARP; VLAN tagging থাকলে অতিরিক্ত field থাকে। FCS ত্রুটি শনাক্ত করতে সাহায্য করে, কিন্তু নিজে frame পুনরায় পাঠায় না।

Switch একই VLAN-এর incoming frame-এর **source MAC** এবং প্রবেশ port শিখে table-এ রাখে। পরিচিত destination হলে সেই port-এ forward করে; অজানা unicast বা broadcast হলে উপযুক্ত VLAN-এর অন্য port-এ flood করে। Dynamic entry নির্দিষ্ট সময় নিষ্ক্রিয় থাকলে age out হতে পারে।

```text
PC-A .10 ---- Fa0/1 [ SW1 ] Fa0/2 ---- PC-B .11
                          \-- Fa0/3 ---- PC-C .12
                  VLAN 1, 192.168.10.0/24
```

## ৩. ARP: IPv4 থেকে local MAC

IPv4 host স্থানীয় next-hop IP-এর MAC না জানলে ARP ব্যবহার করে। একই subnet-এর destination হলে host-এর নিজের MAC, অন্য subnet হলে সাধারণত default gateway-এর MAC প্রয়োজন। IPv6-এ ARP-এর বদলে Neighbor Discovery ব্যবহার হয়।

1. PC-A cache-এ PC-B-এর IP-এর MAC খোঁজে। না পেলে broadcast ARP request পাঠায়: “192.168.10.11 কার?”
2. Switch request একই VLAN-এর অন্য port-এ flood করে। PC-B নিজের address চিনে unicast ARP reply-তে নিজের MAC জানায়।
3. PC-A mapping cache করে এবং ICMP packet-সহ Ethernet frame PC-B-এর MAC-এ পাঠায়। Switch দুই দিকের source MAC শিখে।
4. Cache আগে থেকেই থাকলে নতুন ARP event নাও দেখা যেতে পারে; entry স্থায়ী নয়।

```text
PC-A                 SW1                  PC-B
  |-- ARP request --->|--- broadcast ------>|
  |<-- unicast reply -|<--------------------|
  |-- ICMP frame ---->|--- known port ------>|
```

Router পার হলে পরবর্তী link-এর জন্য Layer 2 frame বদলায়; সাধারণ অবস্থায় end-to-end IP destination অপরিবর্তিত থাকে। NAT থাকলে IP address-ও বদলাতে পারে।

## ৪. Packet Tracer lab

**Device:** একটি 2960 switch এবং তিনটি PC। Copper straight-through cable দিয়ে PC-A, B, C-কে SW1-এর Fa0/1, Fa0/2, Fa0/3-এ যুক্ত করুন। PC-র Desktop → IP Configuration-এ যথাক্রমে `192.168.10.10`, `.11`, `.12` ও mask `255.255.255.0` দিন। এই local lab-এ gateway লাগবে না।

1. Link সবুজ হলে PC-A-এর **Desktop → Command Prompt**-এ চালান:

```text
ipconfig /all
arp -a
ping 192.168.10.11
arp -a
```

`ipconfig /all`-এর সমর্থন simulator version অনুযায়ী বদলাতে পারে; দরকারে `ipconfig` দেখুন। প্রথম ping-এর একটি packet ARP-এর জন্য timeout হতে পারে। Ping-এর পর ARP table-এ `.11`-এর সঙ্গে MAC mapping খুঁজুন।

2. SW1-এর CLI-তে চালান:

```text
Switch> enable
Switch# show interfaces status
Switch# show mac address-table dynamic
```

Connected ports ও dynamic MAC/port entry দেখুন। Exact address ও output বাস্তব lab অনুযায়ী ভিন্ন হবে। PC ও switch-এর command prompt আলাদা।

3. Simulation mode-এ ARP ও ICMP filter করে **Capture/Forward** ব্যবহার করুন। আগে থেকে cache থাকলে উপযুক্ত simulation reset বা ARP cache clear করে আবার পরীক্ষা করুন। PC-C কেন request পায় কিন্তু সাধারণত reply দেয় না, লক্ষ্য করুন।

### সমস্যা সমাধান

- Ping ব্যর্থ হলে cable, port status, একই VLAN, mask ও unique address পরীক্ষা করুন।
- ARP mapping না এলে destination IP ঠিক আছে কি না ও PC-B চালু আছে কি না দেখুন।
- MAC table খালি হলে traffic তৈরি করে আবার দেখুন; entry সময়ের সঙ্গে age out হতে পারে।
- একটি remote destination-এর MAC নয়, gateway-এর MAC দেখা স্বাভাবিক।

## অতিরিক্ত lab: local ও remote destination-এর ARP তুলনা

আগের তিন-PC একই-subnet lab-এর বদলে একটি **নতুন topology** নিন: PC-A → SW1 → R1 G0/0, R1 G0/1 → SW2 → PC-B। Router 1941-এর port model অনুযায়ী মিলিয়ে cable দিন।

```text
PC-A .10 -- SW1 -- R1 G0/0 .1 | R1 G0/1 .1 -- SW2 -- PC-B .10
  192.168.10.0/24                      192.168.20.0/24
```

PC-A `192.168.10.10/24`, gateway `192.168.10.1`; PC-B `192.168.20.10/24`, gateway `192.168.20.1`। R1 CLI-তে:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.10.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 192.168.20.1 255.255.255.0
 no shutdown
 exit
end
show ip interface brief
show ip route
```

PC-A command prompt-এ `ipconfig`, `arp -a`, `ping 192.168.10.1`, `ping 192.168.20.10`, আবার `arp -a` চালান। Gateway-এর local IPv4-to-MAC entry খুঁজুন; PC-B remote হওয়ায় PC-A সাধারণত PC-B-এর MAC-এর জন্য ARP না করে gateway-এর MAC ব্যবহার করে। Router পরের LAN-এর জন্য PC-B-র MAC resolve করে; R1-এ `show ip arp` সমর্থিত হলে পরীক্ষা করুন। SW1 ও SW2-তে `show mac address-table dynamic` দিয়ে **নিজ নিজ** link-এ শেখা source MAC/port দেখুন।

দুই PC থেকে বিপরীত দিকে ping ও প্রত্যেকটির gateway যাচাই করুন। শুরুতে ARP বা switching convergence-এ packet timeout হতে পারে; retry করুন। ARP cache আগে পূর্ণ থাকলে নতুন request দেখা যাবে না; Simulation mode-এর ARP/ICMP event বাস্তবে পর্যবেক্ষণ করুন, cache clear command support অনুমান করবেন না। Output/version ভিন্ন হতে পারে; Packet Tracer-এ এই run এখানে চালানো হয়নি।

## ৫. নিজেকে যাচাই করুন

<details><summary>১. Switch সাধারণত কোন address থেকে শেখে?</summary>

Incoming frame-এর source MAC ও ingress port থেকে।
</details>

<details><summary>২. Broadcast MAC কী?</summary>

`ff:ff:ff:ff:ff:ff`।
</details>

<details><summary>৩. ARP request ও সাধারণ reply কীভাবে পাঠানো হয়?</summary>

Request সাধারণত broadcast এবং reply সাধারণত requester-এর প্রতি unicast।
</details>

<details><summary>৪. Remote IPv4 destination-এ প্রথম hop-এর জন্য কোন MAC দরকার?</summary>

সাধারণত default gateway-এর স্থানীয় interface-এর MAC।
</details>

<details><summary>৫. IPv6 কি ARP ব্যবহার করে?</summary>

না; IPv6 Neighbor Discovery ব্যবহার করে।
</details>

[← আগের অধ্যায়](02-osi-tcp-ip.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](04-real-hardware-cabling.md)
