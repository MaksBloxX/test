Language: **বাংলা (Default)** | [Switch to English](../../en/course/08-enterprise-capstone/28-enterprise-capstone-design.md)

# ২৮. Enterprise Capstone: নকশা ও Baseline

**মডিউল:** ০৮ — Enterprise Capstone<br>
**সময়:** পরিকল্পনা ও baseline build-এর জন্য আনুমানিক ৩–৫ ঘণ্টা<br>
**পূর্বশর্ত:** [VLAN ও trunk](../04-switching-l2-security/13-trunk-inter-vlan-roas.md), [OSPF](../05-routing-redundancy-ipv6/18-dynamic-routing-ospf.md), [HSRP](../05-routing-redundancy-ipv6/19-hsrp-gateway-redundancy.md)<br>
**রিসোর্স:** [সম্পূর্ণ মূল capstone](../../capstone/README.md), [IP ও port plan](../../labs/configs/capstone/plan.json), [device configuration](../../labs/configs/capstone/HQ1.txt), [খালি verification log](../../capstone/VERIFICATION.md)।

## শেখার লক্ষ্য

- HQ, দুটি branch ও test ISP-র logical/physical নকশা পড়া।
- VLAN, gateway, WAN address ও প্রতিটি device-এর ভূমিকা পরিকল্পনা করা।
- পরিষেবা চালুর আগে বিচ্ছিন্ন lab-এ switch ও routing baseline তৈরি করা।
- পরবর্তী integrated test-এর জন্য প্রত্যাশিত ও প্রকৃত ফল আলাদা নথিবদ্ধ করা।

## ১. নকশার উদ্দেশ্য ও সীমা

এই capstone-এ HQ-তে দুটি gateway ও shared server VLAN, BR1/BR2-তে আলাদা LAN এবং চারটি পৃথক private WAN link থাকবে। HQ client gateway-তে HSRP, site-to-site routing-এ OSPF, বহির্মুখী পরীক্ষায় PAT, এবং access control, voice ও wireless একত্রে অনুশীলন করবেন। ISP শুধু **test router**, বাস্তব Internet নয়। DMZ VLAN নিজে firewall নয়।

```text
                         [test ISP] --- EXT-PC
                           /    \
                        HQ1      HQ2
                         | \    / |        HQ-SW -- data / voice / DMZ / admin
                         |  \  /  |                  (HQ1 ও HQ2 trunk)
                         |   \/   |
                         |   /\   |       চারটি আলাদা /30 serial link
                         |  /  \  |
                         BR1    BR2
                          |      |
                       BR1-SW  BR2-SW -- Wi-Fi AP (LAN port)
```

রেখাটি logical: HQ1 ও HQ2 প্রত্যেকে **দুই branch-এর সঙ্গেই একটি করে পৃথক link** এবং HQ-SW-তে একটি করে trunk ব্যবহার করে। বাস্তবে একই port-এ একাধিক cable লাগানো যায় না। এই নকশা প্রস্তুত `.pkt` বা সফল traffic test নয়। Packet Tracer-এ নিজে তৈরি ও পরীক্ষা করতে হবে; version/model অনুযায়ী command বা feature ভিন্ন হতে পারে।

## ২. Device ও port পরিকল্পনা

| Role | প্রস্তাবিত device | কাজ |
| --- | --- | --- |
| HQ1, HQ2, BR1, BR2 | চারটি 2911, প্রত্যেকটিতে HWIC-2T | চার private serial WAN, HQ gateways ও branch routing |
| ISP | একটি 2911 | আলাদা বাইরে-facing test network ও loopback |
| HQ-SW, BR1-SW, BR2-SW | তিনটি 2960 | VLAN access ও router trunk |
| CME | একটি 2811 | HQ voice DHCP ও call control |
| Endpoint | PC, চারটি server, দুটি HQ IP phone, BR2 laptop ও WRT300N | Data, DMZ, voice ও Wi-Fi test |

HWIC লাগানোর আগে router power off করুন, module বসিয়ে power on করুন। প্রতিটি serial cable-এর DCE end HQ-তে রাখলে সরবরাহকৃত HQ config-এর `clock rate 64000` সঠিক পাশে থাকে; `show controllers serial 0/0/0` ও `show controllers serial 0/0/1` দিয়ে নিশ্চিত করুন। Port বা DCE side ভিন্ন হলে plan ও **উভয় endpoint-এর** configuration সংশোধন করুন।

| WAN | HQ endpoint | Branch endpoint | Network |
| --- | --- | --- | --- |
| HQ1–BR1 | HQ1 S0/0/0 `10.255.11.1` | BR1 S0/0/0 `10.255.11.2` | `10.255.11.0/30` |
| HQ2–BR1 | HQ2 S0/0/0 `10.255.12.1` | BR1 S0/0/1 `10.255.12.2` | `10.255.12.0/30` |
| HQ1–BR2 | HQ1 S0/0/1 `10.255.21.1` | BR2 S0/0/0 `10.255.21.2` | `10.255.21.0/30` |
| HQ2–BR2 | HQ2 S0/0/1 `10.255.22.1` | BR2 S0/0/1 `10.255.22.2` | `10.255.22.0/30` |

HQ1/HQ2 G0/0 যথাক্রমে HQ-SW Gi0/1 ও Gi0/2-এ trunk। BR1/BR2 G0/0 নিজ নিজ switch Gi0/1-এ trunk। সম্পূর্ণ switch access-port, ISP ও endpoint mapping [মূল capstone](../../capstone/README.md) ও `plan.json`-এ দেখুন।

## ৩. VLAN ও gateway plan

| Site / উদ্দেশ্য | VLAN | Network | Gateway |
| --- | --- | --- | --- |
| HQ data | 10 | `10.10.10.0/24` | HSRP `10.10.10.1` |
| HQ voice | 20 | `10.10.20.0/24` | HSRP `10.10.20.1` |
| HQ DMZ | 40 | `10.10.40.0/24` | HSRP `10.10.40.1` |
| HQ admin | 99 | `10.10.99.0/24` | HSRP `10.10.99.1` |
| BR1 data / voice | 10 / 20 | `10.20.10.0/24` / `10.20.20.0/24` | `10.20.10.1` / `10.20.20.1` |
| BR2 data / Wi-Fi | 10 / 30 | `10.30.10.0/24` / `10.30.30.0/24` | `10.30.10.1` / `10.30.30.1` |

HQ VLAN-গুলিতে HQ1-এর প্রকৃত interface `.2`, HQ2-এর `.3`, virtual gateway `.1`। HQ1-এর HSRP priority 120 বনাম HQ2-এর 100; উভয়ে preempt করে। HSRP শুধু HQ host gateway-র redundancy, branch gateway নয়। BR1 ও BR2 নিজেদের router ব্যবহার করে। HQ DNS `10.10.40.10`, WEB `10.10.40.20`, MAIL `10.10.40.30`, FTP `10.10.40.40`; প্রতিটির gateway `10.10.40.1`।

ISP-এর test loopback `192.0.2.100/32`; HQ1–ISP `198.51.100.0/30`, HQ2–ISP `198.51.100.4/30`, EXT-PC network `203.0.113.0/24`। এগুলো documentation prefix; বাস্তব public Internet connectivity বোঝায় না।

## ৪. Build: baseline থেকে শুরু

1. Packet Tracer-এ device বসান, serial module ও cable লাগান, plan অনুযায়ী প্রতিটি port label দিন। প্রাথমিক project আলাদা নামে save করুন।
2. [HQ-SW](../../labs/configs/capstone/HQ-SW.txt), [BR1-SW](../../labs/configs/capstone/BR1-SW.txt), [BR2-SW](../../labs/configs/capstone/BR2-SW.txt)-এর role-specific configuration পড়ুন। Model/interface ও VLAN plan মিলে গেলে **শুধু সংশ্লিষ্ট device**-এ অংশ ধরে প্রয়োগ করুন। `show vlan brief` ও `show interfaces trunk` দিয়ে যাচাই করুন।
3. [ISP](../../labs/configs/capstone/ISP.txt), [HQ1](../../labs/configs/capstone/HQ1.txt), [HQ2](../../labs/configs/capstone/HQ2.txt), [BR1](../../labs/configs/capstone/BR1.txt), [BR2](../../labs/configs/capstone/BR2.txt)-এর প্রতিটি file নিজ নিজ role-এ ব্যবহার করুন। এই পূর্ণ template-গুলো শুধু baseline নয়, OSPF, HSRP, ACL ও NAT-ও স্থাপন করে; আগে প্রতিটি অংশ বুঝুন এবং আপনার lab-এর সঙ্গে মেলান। `% Invalid input` এলে থেমে model/command যাচাই করুন, পরে test-এ সীমাবদ্ধতা লিখুন।
4. Router-এ `show ip interface brief`, WAN-এর প্রতিটি সরাসরি neighbor ping, `show ip ospf neighbor` ও `show ip route` পরীক্ষা করুন। Private WAN-এ OSPF area 0; ISP private OSPF neighbor নয়। চার enterprise router-এর প্রত্যেকের দুই serial peer FULL হওয়া **প্রত্যাশা**, পর্যবেক্ষণ নয়।
5. HQ1/HQ2-তে `show standby brief` দেখুন; চারটি HQ VLAN-এ HQ1 Active ও HQ2 Standby প্রত্যাশিত। HQ-PC-তে `10.10.10.11/24`, gateway `10.10.10.1` দিয়ে gateway ping করুন। Client reachability না থাকলে interface, VLAN, trunk ও HSRP ক্রমানুসারে দেখুন।
6. Device configuration save prompt-এ default filename গ্রহণ করে `copy running-config startup-config` সম্পূর্ণ করুন; তারপর **File → Save As** দিয়ে নিজস্ব `.pkt` save করুন। পরিবর্তনের আগে আবার copy রাখুন।

উদাহরণস্বরূপ শুধু BR1-এ, দুই WAN ও neighbor ঠিক থাকলে পূর্ণ role config-এর floating default অংশ:

```text
ip route 0.0.0.0 0.0.0.0 10.255.11.1
ip route 0.0.0.0 0.0.0.0 10.255.12.1 20
```

প্রথমটি পছন্দের পথ; দ্বিতীয়টির administrative distance 20। Next-hop reachability ও route selection পরীক্ষা করুন। শুধু একটি উপরের link বা ISP সমস্যা সবসময় এই static route সরাবে না; HQ1 **পুরো বন্ধ** হওয়ার মতো নির্দিষ্ট fault দিয়ে test করুন। Internet failover বা প্রতিটি fault-এর automatic recovery ধরে নেবেন না।

## ৫. Verification ও পরবর্তী কাজ

| Test | প্রত্যাশিত | আপনার actual evidence |
| --- | --- | --- |
| `show interfaces trunk` | পরিকল্পিত trunk ও allowed VLAN | output/সময় নিজে লিখুন |
| প্রতিটি WAN neighbor ping | চার link-এর দুই প্রান্তে reachability | নিজের ping result |
| `show ip ospf neighbor` | প্রতিটি enterprise router-এ দুটি FULL serial peer | neighbor ID/state লিখুন |
| `show standby brief` | চার HQ VLAN-এ HQ1 Active, HQ2 Standby | actual state লিখুন |
| HQ-PC → `10.10.10.1` | HQ virtual gateway-এ ping | actual result লিখুন |

Service, ACL, NAT, voice, wireless এবং failover-এর পূর্ণ build ও test [মূল capstone-এর ধাপে](../../capstone/README.md) আছে। আলাদা [verification worksheet](../../capstone/VERIFICATION.md)-এ প্রতিটি বাস্তব ফল নথিবদ্ধ করুন। Packet Tracer lab এখানে চালানো হয়নি; সম্পূর্ণ source ও configs migration যাচাই শেষ না হওয়া পর্যন্ত সংরক্ষিত থাকবে।

## ৬. কুইজ

<details><summary>১. HQ client-এর virtual gateway কেন `.1`?</summary>

এটি HSRP virtual address; দুটি physical router যথাক্রমে `.2` ও `.3` ব্যবহার করে।
</details>
<details><summary>২. ISP কি private OSPF peer?</summary>

না; OSPF enterprise private WAN-এ সীমাবদ্ধ।
</details>
<details><summary>৩. DCE পাশে কী বিশেষভাবে পরীক্ষা করবেন?</summary>

Serial controller-এ DCE side ও সেখানকার প্রয়োজনীয় clock rate।
</details>
<details><summary>৪. Floating static route-এর AD 20 কেন?</summary>

পছন্দের static route অনুপস্থিত হলে বেশি administrative distance-এর backup নির্বাচন হতে পারে।
</details>
<details><summary>৫. DMZ VLAN কি নিজেই firewall?</summary>

না; পৃথক VLAN এবং firewall policy এক জিনিস নয়।
</details>

[← আগের অধ্যায়](../07-troubleshooting-practice/27-broken-labs-challenge.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](29-capstone-services-failover.md)
