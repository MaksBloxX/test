Language: **বাংলা (Default)** | [Switch to English](../../en/course/07-troubleshooting-practice/27-broken-labs-challenge.md)

# ২৭. Broken Labs Challenge

**মডিউল:** ০৭ — Troubleshooting ও Practice<br>
**সময়:** প্রতি case আনুমানিক ২০–৩০ মিনিট<br>
**পূর্বশর্ত:** [Troubleshooting পদ্ধতি](25-troubleshooting-methodology.md), [Practice Lab Guide](26-practice-lab-guide.md)<br>
**ল্যাব ফাইল:** [ছয়টি fault script ও নির্দেশনা](../../pkt-files/troubleshooting/README.md)। Script হলো configuration text, ভাঙা `.pkt` নয়।

## শেখার লক্ষ্য

- পরিচিত ভালো baseline থেকে পরিবর্তন ও উপসর্গ তুলনা করা।
- Route, DHCP, VLAN tag, LACP, OSPF ও SSH fault শনাক্ত করা।
- সঠিক device-এ সীমিত correction ও verification করা।
- Expected result ও নিজে পর্যবেক্ষিত ফল আলাদা করে রাখা।

## ১. নিরাপত্তা ও পদ্ধতি

Script-গুলো ইচ্ছাকৃতভাবে configuration বদলে network ভাঙে। **শুধু বিচ্ছিন্ন Packet Tracer lab বা অনুমোদিত simulator-এ** ব্যবহার করুন; বাস্তব network বা অন্যের device-এ নয়। আগে working topology আলাদা `.pkt` নামে save করুন এবং প্রতিটি device-এর `show running-config`, IP/port plan ও কাজ করা ping নথিবদ্ধ করুন। পরিবর্তন মেলেনি বা ভুল device-এ পড়েছে মনে হলে baseline-এ ফিরুন।

```text
working baseline -> save a copy -> one fault on named device
       -> observe symptoms -> inspect show output -> fix one cause
       -> retest both directions/service -> record result
```

নিচের script-এ নির্দিষ্ট device, interface, pool ও address ধরে লেখা আছে। আপনার topology ও simulator model-এ এগুলো **মেলে কি না আগে যাচাই করুন**; `.pkt` ও script একসঙ্গে চলবে এমন স্বয়ংক্রিয় নিশ্চয়তা নেই। Script না পড়ে চ্যালেঞ্জ করতে চাইলে একজন সহপাঠীকে baseline ও target যাচাই করে শুধু বিচ্ছিন্ন copy-তে প্রয়োগ করতে বলুন।

## ২. Case 01: Static route ভুল

**Baseline:** [static routing lab](../../labs/pkt/labs/lesson-02-static-routing.pkt)। **Target:** R2। **Fault:** [broken-01-static-routing.ios](../../labs/faults/broken-01-static-routing.ios)। Script-এর ঠিকানা ও R2-এর baseline মিললে প্রয়োগ করুন।

**উপসর্গ:** দুই LAN-এর ping ব্যর্থ হতে পারে যদিও router interface up। দুই router-এ `show ip route`, `show running-config` ও next-hop reachability দেখুন; forward এবং return পথ আঁকুন।

<details><summary>Hint ও correction দেখুন</summary>

Script R2-তে `192.168.1.0/24`-এর route সরিয়ে `192.168.10.0/24` route যোগ করে। এই exact baseline মিললে R2-তে ভুল route সরিয়ে সঠিক route পুনঃস্থাপন করুন:

```text
configure terminal
no ip route 192.168.10.0 255.255.255.0 10.0.0.1
ip route 192.168.1.0 255.255.255.0 10.0.0.1
end
show ip route
```

তারপর উভয় PC থেকে উভয় দিকে ping করুন। অন্য address plan হলে আগে নিজের plan অনুযায়ী correction ঠিক করুন; অন্ধভাবে এই command চালাবেন না।
</details>

## ৩. Case 02: DHCP pool ভুল

**Baseline:** [DHCP lab](../../labs/pkt/labs/lesson-03-dhcp.pkt)। **Target:** R1। **Fault:** [broken-02-dhcp-starvation.ios](../../labs/faults/broken-02-dhcp-starvation.ios)। Script বিদ্যমান `OFFICE` pool মুছে আবার তৈরি করে; আগে pool-এর সম্পূর্ণ baseline save করুন।

**উপসর্গ:** client lease না পেতে পারে বা ভুল gateway পেতে পারে। `show ip interface brief`, `show ip dhcp pool`, `show ip dhcp binding` ও running configuration তুলনা করুন।

<details><summary>Hint ও correction দেখুন</summary>

Script pool-এ `192.168.11.0/24` এবং gateway `192.168.1.254` বসায়। Interface/approved plan অনুযায়ী সঠিক network ও gateway restore করুন; DNS, exclusions ও অন্য পূর্ববর্তী pool option-ও হারিয়েছে কি না পরীক্ষা করুন। Client lease renew করে IP, mask, gateway ও gateway ping যাচাই করুন।
</details>

## ৪. Case 03: ROAS tag অমিল

**Baseline:** [trunk ও ROAS lab](../../labs/pkt/labs/lesson-06-trunk-inter-vlan.pkt)। **Target:** R1। **Fault:** [broken-03-roas-vlan.ios](../../labs/faults/broken-03-roas-vlan.ios)। Script-এর G0/0.10, IP ও VLAN আপনার baseline-এর সঙ্গে মেলে কি না পরীক্ষা করুন।

**উপসর্গ:** local VLAN ping চললেও gateway বা inter-VLAN ping ব্যর্থ। `show running-config`, `show ip interface brief` ও switch-এ `show interfaces trunk` দেখুন।

<details><summary>Hint ও correction দেখুন</summary>

Script G0/0.10-এ dot1Q tag `100` বসায়। Approved plan-এ VLAN 10 হলে সঠিক tag/IP ওই subinterface-এ restore করুন; parent interface ও trunk allowed VLAN-ও যাচাই করুন। কেবল `up/up` সঠিক tag-এর প্রমাণ নয়। Gateway ও দুই দিকের inter-VLAN ping পুনরায় পরীক্ষা করুন।
</details>

## ৫. Case 04: LACP bundle হচ্ছে না

**Baseline:** [switching lab](../../labs/pkt/labs/lesson-07-switching.pkt)। **Target:** নির্দেশিত SW1 ও SW2-এর পৃথক CLI। **Fault:** [broken-04-etherchannel-stp.ios](../../labs/faults/broken-04-etherchannel-stp.ios)। Script G0/1–2 ও channel-group 1 ব্যবহার করে; lab model/port আগে মিলিয়ে নিন।

**উপসর্গ:** দুই physical link থাকলেও port-channel bundled নয়। দুই প্রান্তে `show etherchannel summary`, `show interfaces trunk` ও member configuration দেখুন।

<details><summary>Hint ও correction দেখুন</summary>

দুই প্রান্ত `passive` হলে কেউ LACP শুরু করে না। Lab plan অনুযায়ী অন্তত এক প্রান্ত `active` করুন; member speed, mode ও allowed/native VLAN-সহ compatibility মিলান। দুই প্রান্তে bundled state ও একটি member বিচ্ছিন্ন করার পর connectivity পরীক্ষা করুন।
</details>

## ৬. Case 05: OSPF neighbor নেই

**Baseline:** [dynamic routing lab](../05-routing-redundancy-ipv6/18-dynamic-routing-ospf.md) বা [মূল তিন-router topology](../../lessons/13-dynamic-routing-ospf.md)। **Target:** R2। **Fault:** [broken-05-ospf-adjacency.ios](../../labs/faults/broken-05-ospf-adjacency.ios)। Script `10.0.12.0/30`, G0/1 ও process 1 ধরে; অধ্যায় ১৮-এর দুই-router plan-এ এগুলো মেলে না—সেখানে আগে script adapt বা matching topology তৈরি করতে হবে।

**উপসর্গ:** transit ping চললেও OSPF neighbor ও remote route নেই। `show ip ospf neighbor`, `show ip protocols`, `show ip interface brief` ও উভয় প্রান্তের area দেখুন।

<details><summary>Hint ও correction দেখুন</summary>

Script transit interface passive করে এবং নির্দিষ্ট network-কে area 1-এ দেয়। Baseline অনুযায়ী transit interface non-passive করুন ও দুই প্রান্তের area/network statement মিলান। Neighbor `FULL`, learned route ও দুই দিকের ping যাচাই করুন; production-এ process reset-এর আগে অনুমতি নিন।
</details>

## ৭. Case 06: SSH lockout

**Baseline:** [SSH lab](../06-security-mgmt-wireless-voip/22-ssh-syslog-ntp.md)। **Target:** R1 console। **Fault:** [broken-06-ssh-lockout.ios](../../labs/faults/broken-06-ssh-lockout.ios)। Console access নিশ্চিত না করে remote-only device-এ কখনো এই script চালাবেন না।

**উপসর্গ:** IP reachability থাকতে পারে কিন্তু SSH login সম্ভব নয়। Console থেকে `show ip ssh` ও VTY configuration দেখুন।

<details><summary>Hint ও correction দেখুন</summary>

Script VTY 0–4-এ `login local` সরায় ও `transport input none` দেয়। Baseline user/key ও অনুমোদিত policy পরীক্ষা করে সংশ্লিষ্ট line-এ `login local` ও `transport input ssh` restore করুন। সঠিক test user দিয়ে SSH পুনরায় পরীক্ষা করুন; অন্য VTY line থাকলে সেগুলোও পর্যালোচনা করুন।
</details>

## ৮. Scorecard ও যাচাই

| Case | Baseline কাজ করছিল? | পরীক্ষিত command | কারণ ও correction | পুনঃপরীক্ষার ফল |
| --- | --- | --- | --- | --- |
| 01–06 | নিজের ফল লিখুন | নিজের output লিখুন | নিজের পরিবর্তন লিখুন | pass/fail ও সময় লিখুন |

Fault script স্বয়ংক্রিয় checker নয়। Packet Tracer/IOS model অনুযায়ী command বা output বদলাতে পারে। আসল test না করে pass লিখবেন না; পুরোনো [সম্পূর্ণ challenge guide](../../Extras/broken-labs-challenge.md) ও script-গুলো এখনও সংরক্ষিত।

## ৯. কুইজ

<details><summary>১. Fault script কোথায় চালানো নিরাপদ?</summary>

অনুমোদিত বিচ্ছিন্ন simulator lab-এর সংরক্ষিত copy-তে; production-এ নয়।
</details>
<details><summary>২. একটি static route থাকলেই কি return route সঠিক?</summary>

না; উভয় দিকের destination ও next hop পরীক্ষা করতে হবে।
</details>
<details><summary>৩. দুই LACP port-ই passive হলে কী সমস্যা হতে পারে?</summary>

কেউ negotiation শুরু না করায় bundle তৈরি নাও হতে পারে।
</details>
<details><summary>৪. OSPF interface passive হলে প্রতিবেশীর কী হতে পারে?</summary>

সেই interface-এ hello না যাওয়ায় adjacency গঠিত নাও হতে পারে।
</details>
<details><summary>৫. SSH lockout fault চালানোর আগে কী নিশ্চিত করবেন?</summary>

বিচ্ছিন্ন lab-এ console ও baseline recovery access।
</details>

[← আগের অধ্যায়](26-practice-lab-guide.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](../08-enterprise-capstone/28-enterprise-capstone-design.md)
