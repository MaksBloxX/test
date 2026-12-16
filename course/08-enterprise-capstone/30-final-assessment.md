Language: **বাংলা (Default)** | [Switch to English](../../en/course/08-enterprise-capstone/30-final-assessment.md)

# ৩০. Final Assessment ও Network Handover

**মডিউল:** ০৮ — Enterprise Capstone<br>
**সময়:** ৩–৪ ঘণ্টা, বা একাধিক সেশনে<br>
**পূর্বশর্ত:** [Capstone design](28-enterprise-capstone-design.md) ও [services/failover](29-capstone-services-failover.md)<br>
**ল্যাব:** নিজের তৈরি capstone `.pkt`; প্রত্যাশিত ফলের জন্য [মূল capstone](../../capstone/README.md) এবং বাস্তব evidence-এর জন্য [verification worksheet](../../capstone/VERIFICATION.md)।

## শেখার লক্ষ্য

- Requirements থেকে অনুমোদিত topology এবং test plan তৈরি করা।
- Connectivity, service, security ও নির্দিষ্ট failover আচরণ পরীক্ষা করা।
- Fault troubleshooting করে সংশোধন ও recovery নথিবদ্ধ করা।
- অন্য শিক্ষার্থী বা administrator-এর জন্য reproducible handover তৈরি করা।

## ১. Assessment: কী বানাবেন?

আগের দুই অধ্যায়ের HQ, BR1, BR2 ও test ISP topology নিজের Packet Tracer-এ তৈরি বা সেখান থেকে পুনর্গঠন করুন। HQ-তে data, voice, DMZ ও admin VLAN; দুটি HQ router-এ HSRP; চারটি private WAN link-এ OSPF; branch floating defaults; DNS/HTTP/MAIL/FTP, BR2 Wi-Fi, ACL, PAT ও HQ voice থাকবে। এটি বিচ্ছিন্ন lab; ISP বাস্তব Internet নয়।

```text
Requirements -> IP/port plan -> build -> baseline tests -> controlled fault
       -> recovery tests -> evidence -> handover
```

প্রথমে নিজের আঁকা diagram-এ প্রতিটি link-এর দুই port, subnet ও gateway চিহ্নিত করুন। প্রতিটি role-এর config ও model সমর্থন পড়ুন; অনুমান করে অন্য device-এ একই file paste করবেন না। অবস্থা save করে পরিবর্তনের আগে আলাদা `.pkt` copy রাখুন। এটি নতুন ready-made `.pkt` নয়।

## ২. Requirements ও evidence matrix

| # | Requirement | Test ও প্রত্যাশিত ফল | রেকর্ড করার evidence |
| --- | --- | --- | --- |
| 1 | চারটি private WAN | প্রতিটি serial interface up/up, প্রতিবেশী IP reachable | দুই পাশে `show ip interface brief`, ping, DCE clock |
| 2 | OSPF area 0 | চার enterprise router-এর প্রত্যেকের দুই serial neighbor FULL; remote LAN route | `show ip ospf neighbor`, `show ip route`; ISP private neighbor নয় |
| 3 | HQ gateway redundancy | চার HQ VLAN-এ HQ1 Active, HQ2 Standby; `.1` VIP | দুই router-এর `show standby brief`, HQ host gateway ping |
| 4 | DMZ services | Wired client থেকে DNS name দিয়ে HTTP, email receive, FTP file transfer | Client source, URL, inbox ও `put/get` ফল |
| 5 | BR2 Wi-Fi ও ACL | Wi-Fi DNS/HTTP অনুমোদিত; DMZ ping/FTP ও HQ admin denied | Browser, negative tests এবং BR2 `show access-lists` counter |
| 6 | External test ও voice | Test ISP loopback-এ PAT; EXT-PC → HQ1 public HTTP; HQ phones register ও call | `show ip nat translations`, browser, phone screen ও ring/answer |
| 7 | নির্দিষ্ট HQ1 failure | HQ1 সম্পূর্ণ power off-এর পর HQ2 active, branch backup default ও নতুন NAT flow | HSRP, route, NAT output ও HQ2 public HTTP; convergence সময় |
| 8 | Recovery | HQ1 ফিরে এলে নতুন session দিয়ে route, gateway ও service retest | Recovery সময়, actual ফল ও সীমাবদ্ধতা |

এগুলো **পূর্বানুমান**, সফলতা নয়। Negative test-এ ব্যর্থ ping-ই expected হতে পারে; interface, ACL counter ও অন্য allowed traffic মিলিয়ে সিদ্ধান্ত নিন। Default route বা HSRP দেখে application success অনুমান করবেন না।

## ৩. পরীক্ষা চালানোর ধারাবাহিকতা

1. নিজের `plan.json`-সদৃশ address/port table ও file নাম লিখুন; চার WAN, দুই trunk ও endpoint-এর প্রকৃত cable মিলিয়ে দেখুন। [সরবরাহকৃত plan](../../labs/configs/capstone/plan.json) পরিবর্তন না করে তুলনা করতে পারেন।
2. LAN ও WAN interface পরীক্ষা করুন: router-এ `show ip interface brief`, switch-এ `show vlan brief` ও `show interfaces trunk`; প্রতিটি direct neighbor ping।
3. `show ip ospf neighbor`, `show ip route` ও `show standby brief` দুই HQ ও branch-এ প্রযোজ্য অনুযায়ী চালান। Routed path কাজ করার পরেই application test শুরু করুন।
4. BR1 wired PC থেকে `http://10.10.40.20` ও `http://www.campus.lab`; BR1 থেকে HQ-তে email পাঠিয়ে HQ client-এ Receive; BR2 wired client থেকে FTP file `put/get` করুন। প্রতিটির actual output বা GUI ফল নথিবদ্ধ করুন।
5. BR2 Wi-Fi-তে browser, DMZ ping ও FTP test করুন। BR1 ও BR2 wired থেকে `10.10.99.10`-তে access test এবং HQ data PC থেকে control test করুন। Branch-এ `show access-lists` before/after counter তুলনা করুন।
6. HQ বা BR1 PC থেকে `192.0.2.100` ping করে HQ1-এ `show ip nat translations` দেখুন। EXT-PC থেকে `http://198.51.100.1` test করুন। ফোনে প্রদর্শিত extension দেখে HQ ফোন-দুটির call পরীক্ষা করুন।
7. Lab-এ HQ1 **সম্পূর্ণ power off** করুন; convergence অপেক্ষা শেষে HQ2 HSRP, branch `show ip route 0.0.0.0`, নতুন outbound translation ও EXT-PC থেকে `http://198.51.100.5` পরীক্ষা করুন। HQ1 ফিরিয়ে নতুন connection দিয়ে retest করুন। এটি একই public IP failover নয়, এবং upstream-only fault সবসময় floating route বদলায় না।

Voice, wireless ও কিছু command simulator version অনুযায়ী সমর্থিত নাও হতে পারে। Unsupported বা অদেখা ফল **not tested/unsupported** হিসেবে লিখুন; অনুমানকে pass করবেন না।

## ৪. Troubleshooting challenge

শুধু বিচ্ছিন্ন lab-এ baseline copy থেকে **একটি** ভুল তৈরি করুন, যেমন BR2 client-এর ভুল gateway, একটি trunk-এর allowed VLAN থেকে প্রয়োজনীয় VLAN বাদ, অথবা BR2 Wi-Fi-তে ভুল DNS। পরিবর্তনের আগে rollback লিখুন। একটি test চালিয়ে প্রমাণ সংগ্রহ করুন; configuration ও test output দেখে মূল কারণ নির্ণয় করুন; সংশোধন করে একই negative ও positive test পুনরায় চালান। তারপর baseline-এ ফিরে আসুন। বাস্তব production-এ deliberate fault করবেন না।

| রেকর্ড | নিজের উত্তর |
| --- | --- |
| Fault ও প্রভাবিত source/destination | লিখুন |
| Expected বনাম observed আচরণ | লিখুন |
| কোন command/GUI evidence কারণ দেখায় | লিখুন |
| Correction ও rollback | লিখুন |
| একই test পুনরায় চালিয়ে ফল | লিখুন |

একাধিক সম্ভাব্য কারণ থাকলে আগে কারণ আলাদা করার test করুন। যেমন Wi-Fi browser ব্যর্থ হলে SSID ও client IP/DNS, gateway, DNS/HTTP ACL counters ও server service দেখুন; DMZ ping নিষিদ্ধ হওয়ায় শুধু ওই ping দিয়ে server down সিদ্ধান্ত নেবেন না।

## ৫. Handover ও স্ব-মূল্যায়ন

নিচের তালিকা পূরণ করে অন্য কাউকে lab পুনরায় পরীক্ষা করতে দিন:

- `.pkt` file name, Packet Tracer version, date ও lab-only scope।
- Topology, address/VLAN/port table, device role ও ব্যবহৃত config version।
- প্রতি test-এর source, destination, protocol, সময়, expected, actual ও `show`/GUI evidence; pass, fail, not tested বা unsupported।
- পরিবর্তন ও rollback, পরিচিত সীমা, অসম্পূর্ণ test এবং পুনরায় চালানোর ধাপ।
- পরীক্ষার account-এর password handover-এ লিখবেন না; প্রয়োজন হলে নিরাপদ পৃথক পদ্ধতি ব্যবহার করুন।

**নিজের scorecard:** উপরের আটটি requirement-এর প্রতিটিকে প্রমাণসহ pass/fail/not tested দিন। আটটিই pass দাবি করতে হলে সব শর্তের প্রকৃত evidence দরকার; একটি test বাকি থাকলে সেটি স্পষ্ট লিখুন। এখানে Packet Tracer চালানো হয়নি এবং কোনো সফল `.pkt` ফল দাবি করা হচ্ছে না। পূর্ণ scenario ও troubleshooting-এর জন্য [মূল capstone](../../capstone/README.md) সংরক্ষিত।

## পুনরায় চালানো যায় এমন handover record

নিজের পর্যবেক্ষণ নথিবদ্ধ করতে নিচের template পূরণ করুন; placeholder-কে প্রকৃত ফল হিসেবে জমা দেবেন না। ব্যক্তিগত credential, password বা secret বাদ দিন।

```text
Lab file ও simulator version: [নিজে লিখুন]
Topology/plan version ও তারিখ: [নিজে লিখুন]
Test ID, source, destination, protocol: [নিজে লিখুন]
Baseline / expected: [নিজে লিখুন]
Actual output বা GUI evidence ও সময়: [নিজে লিখুন]
Status: PASS / FAIL / NOT TESTED / UNSUPPORTED
পরিবর্তিত device/interface, change ও rollback: [নিজে লিখুন]
পরবর্তী পরীক্ষক কীভাবে একই test পুনরায় করবেন: [নিজে লিখুন]
```

উদাহরণস্বরূপ HQ1 power-off test-এর record-এ HQ2 `show standby brief`, BR1/BR2 `show ip route 0.0.0.0`, HQ2-র নতুন `show ip nat translations`, EXT-PC-র নতুন `.5` HTTP test ও প্রত্যেকটির সময় আলাদা রাখুন। একটি output বাকি থাকলে সেই অংশ **NOT TESTED**, সামগ্রিক pass নয়। HQ1 restore-এর পর নতুন session-এ পুনঃপরীক্ষাও আলাদাভাবে নথিবদ্ধ করুন; প্রতিষ্ঠিত NAT session টিকে থাকবে ধরে নেবেন না। উপরে দেখানো template-এ কোনো actual lab ফল দাবি করা হচ্ছে না।

## ৬. কুইজ

<details><summary>১. `show ip route`-এ route থাকলেই HTTP সফল কি?</summary>

না; DNS, ACL, server service ও browser test আলাদা যাচাই দরকার।
</details>
<details><summary>২. Negative ACL test-এর প্রমাণ কী?</summary>

নির্দিষ্ট source থেকে প্রত্যাশিত deny, সংশ্লিষ্ট counter এবং অন্য allowed পথের control test।
</details>
<details><summary>৩. Failover test-এ HQ1-এর শুধু LAN interface বন্ধ করা কেন যথেষ্ট নয়?</summary>

Branch-এর পছন্দের static next hop তবুও reachable থাকতে পারে; এই scenario HQ1 সম্পূর্ণ power off পরীক্ষা করে।
</details>
<details><summary>৪. Simulator command unsupported হলে কী লিখবেন?</summary>

Version ও সীমাবদ্ধতাসহ unsupported/not tested; pass নয়।
</details>
<details><summary>৫. Handover-এ expected ও actual পৃথক কেন?</summary>

নকশার পূর্বানুমানকে প্রমাণিত ফল থেকে আলাদা রাখতে ও অন্যকে পুনরায় পরীক্ষা করতে সাহায্য করতে।
</details>

[← আগের অধ্যায়](29-capstone-services-failover.md) · [কোর্স সূচি](../README.md)
