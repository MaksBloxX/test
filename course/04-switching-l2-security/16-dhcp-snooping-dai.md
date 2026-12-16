Language: **বাংলা (Default)** | [Switch to English](../../en/course/04-switching-l2-security/16-dhcp-snooping-dai.md)

# ১৬. DHCP Snooping ও Dynamic ARP Inspection

**মডিউল:** ০৪ — Switching ও Layer 2 Security  
**সময়:** প্রায় ৯০ মিনিট  
**পূর্বশর্ত:** [DHCP ও DORA](../03-cli-core-services/09-dhcp-dora.md), [MAC ও ARP](../01-foundations/03-mac-ethernet-arp.md), [VLAN](12-vlan-fundamentals.md)  
**ল্যাব ফাইল:** এই বিষয়ের নতুন `.pkt` নেই; নিচের topology নিজে তৈরি ও যাচাই করুন।

## শেখার লক্ষ্য

- Rogue DHCP server ও DHCP Snooping trust boundary ব্যাখ্যা করা।
- Snooping binding table ও DHCP server lease table আলাদা করা।
- Dynamic ARP Inspection (DAI)-এ trusted port ও binding-এর ভূমিকা বোঝা।
- পর্যায়ক্রমে DHCP ও ARP verification করা এবং simulator-এর সীমা চিহ্নিত করা।

## ১. DHCP Snooping ও DAI

অননুমোদিত DHCP server ভুল gateway বা DNS সরবরাহ করতে পারে। **DHCP Snooping**-এ switch বিশ্বস্ত DHCP server-এর দিকে যাওয়া port trusted করে এবং client-facing port সাধারণত untrusted রাখে। Supported switch-এ untrusted port থেকে DHCP server-এর Offer/ACK আটকানোর নীতি প্রয়োগ হতে পারে। Switch সফল DHCP exchange থেকে IP, MAC, VLAN ও interface-সহ **binding table** তৈরি করতে পারে।

**Dynamic ARP Inspection (DAI)** untrusted port-এর ARP packet যাচাই করতে DHCP snooping binding বা প্রযোজ্য ARP ACL ব্যবহার করতে পারে। Trusted port-এর ARP এই binding validation এড়ায়; তাই client বা rogue server-এর port অযথা trusted করা নিরাপত্তা দুর্বল করে। Static host-এর DHCP binding নাও থাকতে পারে: বাস্তব network-এ DAI চালুর আগে যথাযথ ARP ACL বা নকশা প্রয়োজন।

> **Simulator সীমা:** Packet Tracer-এর কিছু version-এ DAI command গ্রহণ হলেও কার্যকর ARP filtering অসমর্থিত বা inactive হতে পারে। Command দেখানো বা ping সফল হওয়া DAI enforcement-এর প্রমাণ নয়। Supported বাস্তব IOS switch বা উপযুক্ত emulator-এ counters ও controlled test দিয়ে আলাদাভাবে যাচাই করতে হবে।

## ২. Lab topology ও পরিকল্পনা

একটি 2960 switch, একটি router, দুটি PC এবং optional rogue server নিন। Router এখানে অনুমোদিত DHCP server। সব endpoint VLAN 10 ও subnet `192.168.10.0/24`-এ থাকবে। Copper straight-through cable ব্যবহার করুন। Router ও switch model-এর interface নাম মিলিয়ে নিন।

```text
R1 G0/0 .1 (অনুমোদিত DHCP) -- G0/1 SW1 (trusted uplink)
                                      |-- Fa0/1 -- PC0 (untrusted)
                                      |-- Fa0/2 -- PC1 (untrusted)
                                      `-- Fa0/3 -- Rogue server .254 (untrusted, optional)
```

| Device | IP / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| PC0 ও PC1 | DHCP; `.21` বা পরবর্তী available address | `192.168.10.1` |
| Optional rogue server | `192.168.10.254 / 255.255.255.0` | `192.168.10.1` |

`.254` rogue server-এর জন্য DHCP থেকে বাদ রাখা হয়েছে। পরীক্ষা বিচ্ছিন্ন simulator lab-এ করুন; বাস্তব network-এ rogue server বা spoofed packet চালাবেন না।

## ৩. ধাপ A: DHCP ও VLAN তৈরি

Router CLI-তে initial dialog এলে `no` দিয়ে user EXEC থেকে চালান:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
no shutdown
exit
ip dhcp excluded-address 192.168.10.1 192.168.10.20
ip dhcp excluded-address 192.168.10.254
ip dhcp pool CLIENTS
network 192.168.10.0 255.255.255.0
default-router 192.168.10.1
end
```

SW1 CLI-তে:

```text
enable
configure terminal
hostname SW1
vlan 10
name CLIENTS
exit
interface range fastEthernet 0/1 - 3
switchport mode access
switchport access vlan 10
exit
interface gigabitEthernet 0/1
switchport mode access
switchport access vlan 10
end
```

PC0 ও PC1-এর **Desktop → IP Configuration → DHCP** নির্বাচন করুন। PC-তে address, mask ও gateway দেখুন; router-এ `show ip interface brief` ও `show ip dhcp binding` চালান। এই পর্যায়ে DHCP সাধারণভাবে কাজ করছে কি না প্রথমে নিশ্চিত করুন।

## ৪. ধাপ B: DHCP Snooping

SW1-এর privileged EXEC থেকে:

```text
configure terminal
ip dhcp snooping
ip dhcp snooping vlan 10
no ip dhcp snooping information option
interface gigabitEthernet 0/1
ip dhcp snooping trust
end
show ip dhcp snooping
show ip dhcp snooping binding
```

এখানে কেবল অনুমোদিত router-গামী G0/1 trusted; Fa0/1–3 untrusted থাকে। `no ip dhcp snooping information option` এই সরল lab-এ option 82 insertion বন্ধ করে, যা কিছু Packet Tracer/router combination-এ সাহায্য করতে পারে; এটি production-এর সার্বজনীন পরামর্শ নয়। Command অসমর্থিত হলে device documentation দেখুন ও প্রকৃত DHCP আচরণ যাচাই করুন।

PC lease renew বা lab reset করে DHCP exchange-এর পর `show ip dhcp snooping binding`-এ দুই client-এর IP/MAC/VLAN/port দেখুন। Router-এর `show ip dhcp binding` হলো **server lease table**, switch-এর snooping binding table নয়। Simulator binding না দেখালে বা অনির্ভরযোগ্য হলে ফল নথিবদ্ধ করুন; DAI ধাপে সফলতা ধরে নেবেন না।

### Optional: rogue DHCP পরীক্ষা

বিচ্ছিন্ন lab-এ Fa0/3-এ server `.254` দিয়ে অন্য gateway প্রস্তাব করা DHCP service চালু করুন। Client renewal-এর সময় untrusted Fa0/3 থেকে rogue Offer/ACK আটকানো হচ্ছে কি না, gateway ও switch counters/output দিয়ে দেখুন। Simulator ঠিকমতো simulate নাও করতে পারে; একা UI-তে packet না দেখা filtering-এর প্রমাণ নয়। পরীক্ষা শেষে rogue DHCP বন্ধ করুন। Fa0/3 trusted করবেন না।

## ৫. ধাপ C: DAI ধারণা ও সতর্ক যাচাই

**শুধু** DHCP client-এর সঠিক snooping binding দেখা গেলে এবং device DAI support করলে, একই বিচ্ছিন্ন lab-এ SW1-তে পরীক্ষা করুন:

```text
configure terminal
ip arp inspection vlan 10
interface gigabitEthernet 0/1
ip arp inspection trust
end
show ip arp inspection
show ip arp inspection interfaces
show ip arp inspection statistics
show ip dhcp snooping binding
```

Client-facing port untrusted রাখুন। প্রত্যাশিত বাস্তব policy-তে client-এর ARP সংশ্লিষ্ট binding-এর সঙ্গে মেলালে forward হতে পারে; invalid ARP drop হতে পারে। Trusted uplink-এর ARP binding validation এড়ায়। Static host, binding expiry বা ভুল trust configuration বৈধ যোগাযোগও ভেঙে দিতে পারে। `show`-তে inactive, unsupported বা counters অবিশ্বস্ত হলে DAI enforcement **অযাচাইকৃত** বলুন; DHCP Snooping-এর ফল থেকে DAI সফল ধরে নেবেন না।

যোগাযোগ হারালে isolated lab-এ DAI বন্ধ করে পুনরায় যাচাই করুন:

```text
configure terminal
no ip arp inspection vlan 10
end
```

Rollback-এর পরও snooping configuration রয়ে যায়। Production-এ যেকোনো পরিবর্তনের আগে অনুমোদিত change ও recovery plan অনুসরণ করুন।

## Controlled rogue-DHCP পরীক্ষা ও evidence matrix

আগের lab-এর একটি **আলাদা copy** নিন। আগে R1-এর legitimate DHCP দিয়ে PC0/PC1-এ gateway `192.168.10.1` এবং SW1-এর `show ip dhcp snooping`, `show ip dhcp snooping binding`-এ সম্ভব হলে client VLAN/port record করুন। Fa0/3 যেন untrusted থাকে। পরীক্ষা শুধু বিচ্ছিন্ন simulator-এ; বাস্তব network-এ rogue DHCP চালাবেন না।

Fa0/3-এ optional Server-PT: static `192.168.10.254/24`, gateway `192.168.10.1`। **Services → DHCP**-এ একটি isolated test pool তৈরি করুন: start `192.168.10.201`, mask `255.255.255.0`, maximum 10, প্রস্তাবিত gateway `192.168.10.254`; server address `.254` যেন router-এর legitimate pool থেকে বাদ থাকে। এটি ইচ্ছাকৃত ভুল gateway, production example নয়। DHCP service On করার আগে baseline copy রাখুন।

Client lease renew করে বা নতুন client ব্যবহার করে প্রকৃত IP/gateway, SW1 trusted interface ও simulator-এ DHCP Offer/ACK পর্যবেক্ষণ করুন। Legitimate ও rogue pool একই VLAN-এ কাজ করে, তাই **একবার legitimate lease পাওয়া মাত্রই rogue filtering প্রমাণ হয় না**: DHCP race, cached lease বা simulator সীমা ফল প্রভাবিত করতে পারে। সমর্থিত হলে switch counters ও Simulation event-এ untrusted Fa0/3 থেকে rogue Offer/ACK drop-এর পৃথক evidence নিন। কাজ শেষে rogue service Off করুন।

| পর্যবেক্ষণ | নিরাপদ সিদ্ধান্ত |
| --- | --- |
| Client gateway `.1`, কিন্তু rogue Offer/drop দেখা যায়নি | Legitimate lease পেয়েছে; filtering এখনও প্রমাণিত নয়। |
| Client gateway `.254` | Policy বা simulator support ব্যর্থ/ভুল; সফল বলে রিপোর্ট নয়। |
| দুই client binding সঠিক VLAN/port-এ দেখা যায় | এই run-এ binding evidence আছে; DAI enforcement আলাদা পরীক্ষা। |
| DAI config দেখা যায় কিন্তু inactive/কোনো নির্ভরযোগ্য counter নেই | DAI enforcement **অযাচাইকৃত**। |

DAI stage-এর আগে binding সঠিক ও feature supported কি না যাচাই করুন। Static server `.254`-এর DHCP binding নেই; তাকে অকারণে trusted করবেন না। DAI-র জন্য static host-এ device-supported ARP ACL বা অন্য অনুমোদিত পরিকল্পনা লাগতে পারে। DAI-এর পরে বৈধ client traffic ভাঙলে পূর্বের section-এর `no ip arp inspection vlan 10` rollback ব্যবহার করে পুনরায় test করুন। `show ip dhcp binding` router lease table আর `show ip dhcp snooping binding` switch database—দুটি আলাদা। Packet Tracer-এ এই নতুন test চালানো হয়নি।

## ৬. সমস্যা সমাধান

- **DHCP lease নেই:** link, VLAN, router pool, snooping VLAN ও শুধুমাত্র সঠিক uplink trusted কি না দেখুন।
- **Snooping binding খালি:** lease renew করে `show ip dhcp snooping binding` ও device support পরীক্ষা করুন; binding না থাকলে DAI ধাপ এড়িয়ে যান।
- **DAI-এর পরে gateway ping ব্যর্থ:** binding, ARP ACL-এর প্রয়োজন, VLAN ও trusted uplink দেখুন; lab-এ rollback করুন।
- **Rogue gateway client-এ এসেছে:** DHCP trust boundary ও actual simulator support পরীক্ষা করুন; এটিকে সফল filtering বলবেন না।
- Configuration persist করা দরকার হলে ফল যাচাইয়ের পর প্রাসঙ্গিক device-এ `copy running-config startup-config` ব্যবহার করুন।

## ৭. কুইজ

<details><summary>১. DHCP Snooping-এ সাধারণত কোন port trusted?</summary>

অনুমোদিত DHCP server-এর দিকে যাওয়া সঠিক uplink; client port সাধারণত untrusted।
</details>
<details><summary>২. Switch-এর snooping binding-এ কী তথ্য থাকতে পারে?</summary>

Client-এর IP, MAC, VLAN ও interface-সহ lease-সম্পর্কিত তথ্য।
</details>
<details><summary>৩. DAI কী যাচাই করতে binding ব্যবহার করতে পারে?</summary>

Untrusted port-এ প্রাপ্ত ARP packet।
</details>
<details><summary>৪. Static host-এর DHCP binding না থাকলে কী ভাবতে হবে?</summary>

DAI-সমর্থিত network-এ উপযুক্ত ARP ACL বা অন্য নকশা ছাড়া বৈধ ARP-ও drop হতে পারে।
</details>
<details><summary>৫. Packet Tracer-এ DAI command গ্রহণ হলেই কি enforcement প্রমাণিত?</summary>

না; simulator support ও controlled filtering test আলাদাভাবে যাচাই করতে হয়।
</details>

[← আগের অধ্যায়](15-multilayer-switch-svi.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](../05-routing-redundancy-ipv6/17-static-default-routing.md)
