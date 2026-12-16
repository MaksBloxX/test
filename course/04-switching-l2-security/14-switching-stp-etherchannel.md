Language: **বাংলা (Default)** | [Switch to English](../../en/course/04-switching-l2-security/14-switching-stp-etherchannel.md)

# ১৪. STP, Port Security ও EtherChannel

**মডিউল:** ০৪ — Switching ও Layer 2 Security  
**সময়:** প্রায় ১২০ মিনিট  
**পূর্বশর্ত:** [VLAN Fundamentals](12-vlan-fundamentals.md) ও [Trunk এবং Inter-VLAN Routing](13-trunk-inter-vlan-roas.md)  
**ল্যাব ফাইল:** [Switching `.pkt`](../../pkt-files/labs/lesson-07-switching.pkt)। নিচের তিনটি lab পৃথক topology হিসেবে তৈরি করুন; প্রস্তুত ফাইলের port ও configuration ভিন্ন হতে পারে।

## শেখার লক্ষ্য

- Layer 2 loop, STP root bridge ও blocked path ব্যাখ্যা করা।
- Switch port security configure ও violation যাচাই করা।
- LACP দিয়ে দুটি physical link-কে EtherChannel-এ যুক্ত করা।
- প্রতিটি lab-এ বাস্তব state ও connectivity যাচাই করা।

## ১. STP: loop প্রতিরোধ

Redundant Layer 2 link বিকল্প পথ দেয়, কিন্তু loop থাকলে broadcast বারবার ঘুরে broadcast storm এবং MAC table instability তৈরি করতে পারে। **Spanning Tree Protocol (STP)** BPDU বিনিময় করে একটি loop-free logical topology নির্ধারণ করে; redundant port-এর কোনোটি forwarding থেকে বাদ থাকতে পারে। এটি physical cable খুলে দেয় না।

STP bridge ID-এর ভিত্তিতে root bridge নির্বাচন করে; priority কম হলে root হওয়ার সম্ভাবনা বেশি, tie হলে MAC address বিবেচিত হয়। Non-root switch root-এর দিকে সর্বোত্তম পথের port নির্বাচন করে; segment-এ designated port এবং বিকল্প blocked/discarding port থাকতে পারে। সঠিক role, state ও convergence সময় STP variant এবং topology অনুযায়ী আলাদা।

```text
             SW1 (নির্ধারিত root)
             /                  \
           SW2 ---------------- SW3
                redundant link
      STP একটি বিকল্প পথ forwarding থেকে বাদ রাখতে পারে
```

### Lab A: তিনটি switch

তিনটি 2960 switch-এ VLAN 10 তৈরি করুন। SW1 Fa0/23 ↔ SW2 Fa0/23, SW2 Fa0/24 ↔ SW3 Fa0/23, SW3 Fa0/24 ↔ SW1 Fa0/24 সংযোগ করুন। PC থাকলে VLAN 10 access port-এ সংযুক্ত করুন। **শুধু বিচ্ছিন্ন Packet Tracer lab-এ** loop তৈরি করুন; বাস্তব network-এ অনুমতি ছাড়া redundant cable লাগাবেন না।

প্রতিটি switch-এ user EXEC থেকে VLAN তৈরি ও inter-switch port trunk configure করুন:

```text
enable
configure terminal
vlan 10
name LAB
exit
interface range fastEthernet 0/23 - 24
switchport mode trunk
switchport trunk allowed vlan 10
end
```

SW1-এ privileged EXEC থেকে VLAN 10-এর root priority কমানোর চেষ্টা করুন:

```text
configure terminal
spanning-tree vlan 10 root primary
end
show spanning-tree vlan 10
```

SW2 ও SW3-তেও `show spanning-tree vlan 10` চালান। Root ID, bridge ID, root/designated port এবং blocking বা alternate/discarding state দেখুন। `root primary` root হওয়ার জন্য priority বেছে নেয়; অন্য switch-এ আরও কম priority থাকলে ফল যাচাই করা জরুরি। STP convergence-এর জন্য অপেক্ষা করুন। একটি forwarding link বিচ্ছিন্ন করে নতুন state পর্যবেক্ষণ করুন; সুনির্দিষ্ট port আগে থেকে ধরে নেবেন না।

## ২. Port security

Port security একটি switch access port-এ শেখা বা নির্দিষ্ট secure MAC-এর সংখ্যা ও আচরণ সীমিত করতে পারে। **Sticky** শেখা MAC running configuration-এ যোগ করতে পারে; reload-এর পর রাখতে চাইলে configuration save করতে হয়। এটি authentication বা সম্পূর্ণ network security-এর বিকল্প নয়।

Violation mode: `protect` অতিরিক্ত source-এর traffic নীরবে drop করতে পারে; `restrict` drop-এর সঙ্গে counter/log দিতে পারে; `shutdown` সাধারণত port-কে error-disabled করে। Simulator ও IOS version অনুযায়ী support/output ভিন্ন হতে পারে।

### Lab B: একটি access port

নতুন lab-এ SW1 Fa0/1-এ PC0 যুক্ত করুন। PC-তে IP দিন এবং একই VLAN-এর আরেক host-এ ping করে traffic তৈরি করুন। SW1-এ:

```text
enable
configure terminal
interface fastEthernet 0/1
switchport mode access
switchport port-security
switchport port-security maximum 1
switchport port-security mac-address sticky
switchport port-security violation restrict
end
show port-security interface fastEthernet 0/1
show port-security address
```

Traffic পাঠানোর পর secure MAC ও violation counter পরীক্ষা করুন। Lab-এ অন্য PC দিয়ে একই port-এ নতুন source MAC থেকে traffic পাঠিয়ে `restrict` mode-এর counter/drop দেখুন। Port-এর অনুমোদিত MAC নিজে থেকে বদলে যাবে ধরে নেবেন না। `shutdown` পরীক্ষা করলে error-disabled হওয়ার কারণ সংশোধনের পরে, অনুমোদন নিয়ে interface-এ `shutdown` ও `no shutdown` দিয়ে recovery করুন। Production-এ recovery policy ও ব্যবহারকারীর প্রভাব আগে যাচাই করুন। Configuration সংরক্ষণ দরকার হলে privileged EXEC-এ `copy running-config startup-config` দিন।

## ৩. EtherChannel ও LACP

**EtherChannel** একাধিক compatible physical link-কে একটি logical port-channel হিসেবে ব্যবহার করে। **LACP** peer-এর সঙ্গে bundling negotiate করে; একটি switch-এর `active` ও অন্যটির `active` বা `passive` mode সাধারণত negotiation করতে পারে। Member port-এর speed, duplex, trunk/access mode, native VLAN ও allowed VLAN মিলতে হবে। STP সাধারণত bundle-কে একটি logical link হিসেবে দেখে; একটি single flow-এর throughput সব member bandwidth-এর যোগফল হবে—এমন নিশ্চয়তা নেই।

```text
            Fa0/23 ================= Fa0/23
        SW1       \  Port-channel 1  /       SW2
            Fa0/24 ================= Fa0/24
                  LACP trunk, VLAN 10
```

### Lab C: দুটি switch ও দুটি link

নতুন topology-তে SW1 Fa0/23 ↔ SW2 Fa0/23 এবং SW1 Fa0/24 ↔ SW2 Fa0/24 যুক্ত করুন। উভয় switch-এ নিচের configuration আলাদাভাবে চালান। এটি নতুন lab-এর উদাহরণ: আগের STP lab-এর port-এ পুরোনো configuration থাকলে আগে পর্যালোচনা করুন।

```text
enable
configure terminal
vlan 10
name LAB
exit
interface range fastEthernet 0/23 - 24
switchport mode trunk
switchport trunk allowed vlan 10
channel-group 1 mode active
exit
interface port-channel 1
switchport mode trunk
switchport trunk allowed vlan 10
end
show etherchannel summary
show interfaces trunk
show spanning-tree vlan 10
```

দুই প্রান্তে `show etherchannel summary`-এ port-channel ও member port bundled কি না দেখুন; অনেক IOS output-এ `P` bundled বোঝায়। `show interfaces trunk` ও STP state-ও পরীক্ষা করুন। VLAN 10-এর access port-এ দুই পাশে একটি করে একই subnet-এর PC যুক্ত করে ping করুন। একটি member link বিচ্ছিন্ন করে বাকি member ও connectivity দেখুন; failover সফল হয়েছে কি না নিজের simulator-এ যাচাই করুন।

## ৪. সমস্যা সমাধান

- **STP-তে প্রত্যাশিত root নেই:** VLAN অস্তিত্ব, bridge priority ও `show spanning-tree vlan 10` দেখুন; convergence-এর জন্য অপেক্ষা করুন।
- **Port security violation:** `show port-security interface fastEthernet 0/1`, secure MAC, maximum ও violation mode দেখুন। কারণ না বুঝে port চালু করবেন না।
- **EtherChannel bundle হয় না:** উভয় প্রান্তের LACP mode, physical link ও member configuration consistency পরীক্ষা করুন। `show etherchannel summary` এবং `show interfaces trunk` ব্যবহার করুন।
- **Ping ব্যর্থ:** VLAN membership, trunk allowed list, PC address/mask ও STP forwarding state যাচাই করুন। Lab-এর command ও output model/version অনুযায়ী ভিন্ন হতে পারে।

## ৫. কুইজ

<details><summary>১. STP কেন ব্যবহার করা হয়?</summary>

Redundant Layer 2 topology-তে loop-free logical পথ গড়তে।
</details>
<details><summary>২. STP root নির্বাচন সাধারণত কোন তথ্য ব্যবহার করে?</summary>

Bridge ID—priority ও MAC address।
</details>
<details><summary>৩. Port security-র `restrict` mode কী করতে পারে?</summary>

Violation traffic drop করে এবং counter/log দেখাতে পারে।
</details>
<details><summary>৪. LACP কী করে?</summary>

সঙ্গত member link-গুলোকে EtherChannel হিসেবে negotiate করতে সাহায্য করে।
</details>
<details><summary>৫. EtherChannel-এর একটি flow কি সব member bandwidth পাবে?</summary>

নিশ্চিত নয়; load distribution নির্ভর করে device-এর hashing পদ্ধতির ওপর।
</details>

[← আগের অধ্যায়](13-trunk-inter-vlan-roas.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](15-multilayer-switch-svi.md)
