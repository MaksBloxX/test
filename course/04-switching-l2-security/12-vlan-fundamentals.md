Language: **বাংলা (Default)** | [Switch to English](../../en/course/04-switching-l2-security/12-vlan-fundamentals.md)

# ১২. VLAN Fundamentals ও Isolation

**মডিউল:** ০৪ — Switching ও Layer 2 Security  
**সময়:** প্রায় ৭৫ মিনিট  
**পূর্বশর্ত:** [MAC, Ethernet ও ARP](../01-foundations/03-mac-ethernet-arp.md), [Router CLI](../03-cli-core-services/08-router-cli-basics.md)  
**ল্যাব ফাইল:** [VLAN `.pkt`](../../labs/pkt/labs/lesson-05-vlan.pkt); নিচের topology নিজেও তৈরি করতে পারেন।

## শেখার লক্ষ্য

- VLAN ও broadcast domain-এর সম্পর্ক ব্যাখ্যা করা।
- Switch-এ VLAN তৈরি করে access port assign করা।
- একই VLAN-এর যোগাযোগ ও ভিন্ন VLAN-এর isolation পরীক্ষা করা।
- VLAN, port state ও MAC table ব্যবহার করে সমস্যা নির্ণয় করা।

## ১. VLAN কী?

**Virtual LAN (VLAN)** একটি switch-এর port-গুলোকে পৃথক Layer 2 broadcast domain-এ ভাগ করে। যেমন একই physical switch-এ অফিস ও ল্যাবকে দুটি VLAN-এ রাখা যায়। একটি VLAN-এর broadcast অন্য VLAN-এ switch স্বাভাবিকভাবে forward করে না। VLAN-কে subnet-এর সঙ্গে পরিকল্পনামাফিক মিলিয়ে ব্যবহার করা হয়, তবে VLAN একটি Layer 2 ধারণা এবং IPv4 subnet Layer 3 ধারণা; তারা এক জিনিস নয়।

একটি **access port** সাধারণত একটি data VLAN-এর endpoint যুক্ত করে। ভিন্ন VLAN-এর মধ্যে যোগাযোগ চাইলে উপযুক্ত Layer 3 routing ও policy দরকার; এই lab-এ router বা inter-VLAN routing নেই, তাই cross-VLAN ping ব্যর্থ হওয়াই প্রত্যাশিত। VLAN বিচ্ছিন্নতা একা সম্পূর্ণ security policy নয়।

```text
       এক physical switch, দুটি Layer 2 broadcast domain

 PC0 .10 -- Fa0/1 [ VLAN 10 | VLAN 20 ] Fa0/3 -- PC2 .10
 PC1 .11 -- Fa0/2 [          SW1      ] Fa0/4 -- PC3 .11
  192.168.10.0/24                    192.168.20.0/24
```

## ২. Lab: দুটি VLAN

একটি 2960 switch এবং চারটি PC নিন। PC-গুলোকে copper straight-through cable দিয়ে নিচের port-এ সংযোগ করুন। Switch port active হতে কিছুক্ষণ অপেক্ষা করুন।

| PC | Switch port | VLAN | IPv4 / mask |
| --- | --- | --- | --- |
| PC0 | Fa0/1 | 10 | `192.168.10.10 / 255.255.255.0` |
| PC1 | Fa0/2 | 10 | `192.168.10.11 / 255.255.255.0` |
| PC2 | Fa0/3 | 20 | `192.168.20.10 / 255.255.255.0` |
| PC3 | Fa0/4 | 20 | `192.168.20.11 / 255.255.255.0` |

প্রতিটি PC-র **Desktop → IP Configuration**-এ static address ও mask দিন। এই isolation lab-এ default gateway খালি রাখুন; এখানে gateway বা routing configure করা হচ্ছে না।

### Switch configuration

Switch CLI-তে user EXEC prompt থেকে নিচের command চালান। Port নাম আপনার model-এর সঙ্গে মিলিয়ে নিন; prompt command-এর অংশ নয়।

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
end
copy running-config startup-config
```

`interface range fastEthernet 0/1 - 2` নির্বাচিত দুই port-এ একই command প্রয়োগ করে; অন্য port যোগ করলে range topology অনুযায়ী বদলাতে হবে। `switchport mode access` port-কে access mode-এ স্থাপন করে, আর `switchport access vlan` data VLAN নির্ধারণ করে। Save prompt এলে ডিফল্ট filename গ্রহণ করুন।

## ৩. যাচাই

Switch-এর privileged EXEC-এ:

```text
show vlan brief
show interfaces status
show mac address-table dynamic
```

`show vlan brief`-এ VLAN 10-এ Fa0/1–2 ও VLAN 20-এ Fa0/3–4 দেখুন। `show interfaces status`-এ সংযুক্ত port-গুলোর status দেখুন। Traffic তৈরি হওয়ার পর dynamic MAC table-এ প্রতিটি PC-র MAC সংশ্লিষ্ট VLAN ও port-এ দেখা যেতে পারে; exact output simulator ও model অনুযায়ী বদলায়।

PC0 command prompt থেকে:

```text
ipconfig
ping 192.168.10.11
ping 192.168.20.10
```

PC2 থেকে `ping 192.168.20.11`-ও চালান। প্রত্যাশা: PC0 → PC1 এবং PC2 → PC3 সফল; PC0 → PC2 ব্যর্থ, কারণ এই lab-এ তাদের জন্য gateway বা routing নেই। প্রথম ping packet ARP resolution-এর সময় timeout হতে পারে; আবার চেষ্টা করুন। কেবল cross-VLAN ping ব্যর্থ হলেই switch VLAN configuration নিখুঁত—এমন প্রমাণ নয়; VLAN table ও port assignment-ও পরীক্ষা করুন।

## ৪. সমস্যা সমাধান

- **একই VLAN-এ ping ব্যর্থ:** PC address/mask, duplicate IP, cable, port status এবং দুই port একই VLAN-এ কি না দেখুন।
- **VLAN-এ প্রত্যাশিত port নেই:** `show vlan brief` ও running configuration দেখে সঠিক interface-এ `switchport access vlan` দিন।
- **MAC table খালি:** আগে ping করে traffic তৈরি করুন; dynamic entry সময়ের সঙ্গে age out হয়।
- **ভিন্ন VLAN-এ যোগাযোগ দরকার:** এই lab-এ gateway নেই; পরবর্তী trunk ও inter-VLAN routing অধ্যায়ে তা তৈরি হবে। IP address একই subnet করলেই VLAN boundary তুলে দেওয়া যায় না।

## অতিরিক্ত lab: ভুল access VLAN শনাক্ত ও restore

উপরের চার-PC topology সচল করে একটি আলাদা `.pkt` copy save করুন। PC0 → PC1 এবং PC2 → PC3 ping, SW1-এ `show vlan brief`, `show interfaces status` ও `show mac address-table dynamic` রেকর্ড করুন। PC0/PC1 দুজনেই `192.168.10.0/24`-এ এবং Fa0/1–2 VLAN 10-এ আছে নিশ্চিত করুন।

শুধু বিচ্ছিন্ন lab-এ SW1 Fa0/2-কে ইচ্ছাকৃত ভুল VLAN 20-এ দিন; PC1-এর IP বদলাবেন না:

```text
enable
configure terminal
interface fastEthernet 0/2
 switchport access vlan 20
end
show vlan brief
show interfaces fastEthernet 0/2 switchport
```

PC0 থেকে `ping 192.168.10.11` আবার চালান। দুজনের IP একই subnet হলেও তাদের access port ভিন্ন VLAN হওয়ায় Layer 2 বিচ্ছিন্ন; baseline ping ব্যর্থ হওয়ার প্রত্যাশা। PC1 থেকে traffic পাঠিয়ে `show mac address-table dynamic`-এ তার MAC কোন VLAN/port-এ শেখা হচ্ছে দেখুন; আগে দেখা entry সঙ্গে সঙ্গেই না বদলালে traffic ও aging সময় বিবেচনা করুন। VLAN 20-তে PC1-এর IP `192.168.10.11/24` থাকায় PC2/PC3-এর `/24` plan-এর সঙ্গে সেটি মেলে না—ভুল VLAN-এ সরানো মানেই তাদের সঙ্গে IP যোগাযোগ হবে না।

**Restore:** SW1-এ `configure terminal` → `interface fastEthernet 0/2` → `switchport access vlan 10` → `end`। `show vlan brief` ও PC0 ↔ PC1 ping দুই দিকে পুনরায় পরীক্ষা করুন; প্রাথমিক ARP/STP delay হলে retry করুন। শুধু সঠিক configuration ফিরে এলে save বিবেচনা করুন। বাস্তব device-এ এমন fault তৈরি করবেন না। Packet Tracer-এ এই run এখানে করা হয়নি।

## ৫. কুইজ

<details><summary>১. একটি VLAN কী পৃথক করে?</summary>

একটি Layer 2 broadcast domain।
</details>
<details><summary>২. Access port-এ data VLAN নির্ধারণের command কী?</summary>

Interface configuration mode-এ `switchport access vlan <id>`।
</details>
<details><summary>৩. VLAN 10 ও VLAN 20-এর মধ্যে যোগাযোগের জন্য কী দরকার?</summary>

উপযুক্ত Layer 3 routing ও gateway; প্রযোজ্য policy-ও মানতে হবে।
</details>
<details><summary>৪. VLAN-এ কোন port আছে দেখতে কোন command?</summary>

`show vlan brief`।
</details>
<details><summary>৫. VLAN আর IPv4 subnet কি একই জিনিস?</summary>

না; VLAN Layer 2 broadcast domain এবং IPv4 subnet Layer 3 addressing ধারণা।
</details>

[← আগের অধ্যায়](../03-cli-core-services/11-ftp-email-shared-printer.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](13-trunk-inter-vlan-roas.md)
