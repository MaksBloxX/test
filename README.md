Language: **বাংলা (Default)** | [Switch to English](README.en.md)

> [CLI cheat sheet](reference/v2/cli-cheatsheet.md) · [Tools](tools/README.md)

> [Lab রিসোর্স](labs/README.md) — migration চলাকালে নতুন কাঠামোতে staged copy।

> **v2 কোর্স:** [৩০ অধ্যায়ের খসড়া](course/README.md) · [৩০ দিনের রোডম্যাপ](ROADMAP.v2.md)। পুরোনো বিষয়ের পূর্ণ migration ও যাচাই এখনও চলছে।

<div align="center">

# 🌐 Cisco Packet Tracer Lab

**বাংলা ও English-এ হাতে-কলমে নেটওয়ার্কিং এবং CCNA শেখার রিসোর্স**

প্রথম CLI কমান্ড থেকে VLAN, OSPF, IPv6 এবং enterprise capstone পর্যন্ত — নিজের গতিতে শিখে তৈরি করো।

![Version](https://img.shields.io/badge/version-4.0-0969da?style=flat-square)
![Languages](https://img.shields.io/badge/language-Bangla%20%2B%20English-006a4e?style=flat-square)
![Lessons](https://img.shields.io/badge/practical%20lessons-18-8250df?style=flat-square)
![CCNA](https://img.shields.io/badge/CCNA%20fundamentals-9%20chapters-0969da?style=flat-square)

[v2 ধারাবাহিক কোর্স](course/README.md) · [শেখা শুরু](#usage) · [লেসনসমূহ](#lessons) · [CCNA](ccna-fundamentals/README.md) · [English](en/README.md) · [Capstone](capstone/README.md) · [রোডম্যাপ](ROADMAP.md)

</div>

---

## পরিচিতি

এটি **EBAUB Computer Networking Lab** ও **CCNA (200-301) Practical** প্রস্তুতির জন্য একটি দ্বিভাষিক রিসোর্স হাব। এখানে ধারণা, ধাপে-ধাপে ল্যাব, যাচাই এবং সমস্যা সমাধান একসাথে পাবে।

![ল্যাব, CCNA থিওরি, রেফারেন্স ও টুল নিয়ে রিপোজিটরির সংক্ষিপ্ত মানচিত্র](assets/diagrams/repo-overview.svg)

## এক নজরে

| রিসোর্স | কী আছে |
| :--- | :--- |
| [📚 Practical lessons](lessons/README.md) | ১৮টি লেসন: Router CLI থেকে SVI, HSRP ও IPv6 |
| [🎓 CCNA fundamentals](ccna-fundamentals/README.md) | ৯টি অধ্যায় ও ৬৮টি কুইজ; practical-সহ মোট ৮৬টি প্রশ্ন |
| [📦 Extra labs](Extras/README.md) | ৮টি গাইড: সার্ভার, টপোলজি, VoIP ও Layer-2 security |
| [🏆 Multi-campus capstone](capstone/README.md) | HQ, দুই branch, ISP test ও DMZ নিয়ে build-along এবং ৯টি device config |
| [🧰 Lab files](pkt-files/README.md) | ১৮টি আগের `.pkt` ফাইল ও ৬টি troubleshooting `.ios` স্ক্রিপ্ট |
| [🌐 English track](en/README.md) | ৩৫টি companion guide ও একটি capstone guide |
| [🖼️ Visuals](assets/diagrams/README.md) | ৫৮টি SVG ও [২৬টি GIF walkthrough](GIF-CATALOG.md) |
| [📖 Reference](reference/README.md) ও [🛠️ Tools](scripts/README.md) | বাংলা বই, CLI cheat-sheet ও Python টুল |

> **ল্যাব ব্যবহারের আগে:** ডায়াগ্রাম ও GIF শিক্ষামূলক illustration, আসল Packet Tracer recording নয়। লেসন ১৬–১৮, Extra ০৭–০৮ এবং v4 capstone-এর নতুন `.pkt` দেওয়া নেই; এগুলো নিজে তৈরি ও পরীক্ষা করতে হবে। DAI filtering-এর আচরণ Packet Tracer-এ অনিশ্চিত। Capstone-এর [verification worksheet](capstone/VERIFICATION.md) নিজস্ব পরীক্ষার ফলের জন্য খালি রাখা হয়েছে।

<a id="usage"></a>

## 🚀 দ্রুত শুরু

1. [Cisco Packet Tracer](https://www.netacad.com/courses/packet-tracer) ইনস্টল করো; একটি ফ্রি NetAcad অ্যাকাউন্ট লাগবে।
2. রিপোজিটরির ফাইল ডাউনলোড বা ক্লোন করো, যাতে ল্যাব ফাইল অফলাইনেও ব্যবহার করতে পারো।
3. [লেসন ০১: Router CLI Basics](lessons/01-router-cli-basics.md) দিয়ে শুরু করো অথবা নিচের [শেখার পথ](#tracks) বেছে নাও।
4. ছবি ও গাইড অনুসরণ করে নিজে topology তৈরি করো এবং `show` ও `ping` দিয়ে ফল যাচাই করো।

[English track](en/README.md) · [লোকাল ওয়েব পোর্টাল](PORTAL.md) · [৭ দিনের ক্র্যাশ প্ল্যান](ROADMAP.md#student-roadmap)

---

<a id="tracks"></a>

## 🚦 কোথা থেকে শুরু করবে? (৩টি শেখার পথ)

তোমার বর্তমান অবস্থা ও হাতে থাকা সময় অনুযায়ী যেকোনো একটি পথ বেছে নাও:

| ট্র্যাক | কাদের জন্য সেরা | কীভাবে এগোবে |
| :--- | :--- | :--- |
| **🅰️ [হাতে-কলমে ল্যাব ট্র্যাক](lessons/01-router-cli-basics.md)**<br>*(Config-First)* | *"আজই Packet Tracer খুলে রাউটার ও নেটওয়ার্ক বানাতে চাই"* — ভার্সিটি ল্যাব চলছে এমন শিক্ষার্থী | **[লেসন ০১](lessons/01-router-cli-basics.md) → [লেসন ০৮](lessons/08-final-project.md)** → **[১৩–১৫](lessons/13-dynamic-routing-ospf.md)** → **[১৬–১৮ (SVI/HSRP/IPv6)](lessons/16-multilayer-switch-svi.md)** → [Extra Labs](Extras/README.md) |
| **🅱️ [তত্ত্ব-থেকে-ল্যাব ট্র্যাক](ccna-fundamentals/README.md)**<br>*(Theory-First)* | *"আগে একদম গোড়া থেকে OSI, IP ও Subnetting পরিষ্কার বুঝব, তারপর কমান্ড লিখব"* | **[CCNA ০১](ccna-fundamentals/01-network-basics.md) → [০৯](ccna-fundamentals/09-capstone-university-lab.md)** শেষে [লেসন ১৬–১৮](lessons/README.md) দিয়ে L3/IPv6-ও অনুশীলন |
| **🏆 [মাস্টার কম্বো ট্র্যাক](ROADMAP.md#student-roadmap)**<br>*(সবচেয়ে কার্যকর!)* | CCNA প্রস্তুতি (৩০ দিনের মূল রুটিন + ৫ দিনের ঐচ্ছিক Phase 3) | **CCNA ০১–০৬** → **লেসন ০১–১৫** → **CCNA ০৭–০৯** → **[দিন ৩১–৩৫: Phase 3](ROADMAP.md#student-roadmap)** → **[v4.0 HQ/২ branch capstone](capstone/README.md)** |

> ⏱️ **সামনেই ভার্সিটি ল্যাব ফাইনাল বা ভাইভা?** — সরাসরি দেখে নাও আমাদের **[⚡ ৭ দিনের ক্র্যাশ প্ল্যান (ROADMAP.md)](ROADMAP.md#student-roadmap)**!

---

<a id="lessons"></a>

## 📚 মূল কোর্স: ১৮টি সিরিয়াল লেসন (`lessons/`)

<table>
<tr>
<th>#</th>
<th>লেসন</th>
<th>কী শিখবে ও হাতে-কলমে কী বানাবে</th>
<th>লেভেল</th>
<th>ল্যাব ফাইল</th>
</tr>

<tr>
<td><b>০১</b></td>
<td><a href="lessons/01-router-cli-basics.md"><b>🖥️ Router CLI Basics ও প্রথম ল্যাব</b></a></td>
<td>CLI Mode (<code>&gt;</code>, <code>#</code>, <code>config</code>, <code>config-if</code>), কমান্ড শর্টকাট ফর্মুলা এবং ১ Router + ১ Switch + ২ PC দিয়ে প্রথম সফল Ping ল্যাব।</td>
<td>🟢 Beginner</td>
<td><a href="pkt-files/labs/lesson-01-router-cli-basics.pkt"><code>lesson-01.pkt</code></a></td>
</tr>

<tr>
<td><b>০২</b></td>
<td><a href="lessons/02-static-routing.md"><b>🛣️ Two Routers + Static Routing</b></a></td>
<td>দুটি আলাদা LAN (<code>192.168.1.0/24</code> ও <code>2.0/24</code>), <code>/30</code> WAN লিংক এবং <code>ip route</code> দিয়ে দ্বিমুখী Static Routing ও <code>show ip route</code> যাচাই।</td>
<td>🟢 Beginner</td>
<td><a href="pkt-files/labs/lesson-02-static-routing.pkt"><code>lesson-02.pkt</code></a></td>
</tr>

<tr>
<td><b>০৩</b></td>
<td><a href="lessons/03-dhcp.md"><b>🎫 Router DHCP Configuration</b></a></td>
<td>DORA প্রক্রিয়া, <code>ip dhcp pool</code> তৈরি, <code>excluded-address</code> দিয়ে Static IP সুরক্ষা, অটো IP ও <code>show ip dhcp binding</code> যাচাই।</td>
<td>🟢 Beginner</td>
<td><a href="pkt-files/labs/lesson-03-dhcp.pkt"><code>lesson-03.pkt</code></a></td>
</tr>

<tr>
<td><b>০৪</b></td>
<td><a href="lessons/04-dns-http-server.md"><b>🌍 DNS Server ও HTTP Web Server</b></a></td>
<td>Server-এ Static IP, DNS A-Record (<code>www.office.local</code>), HTTP ওয়েবসাইট হোস্টিং, একাধিক সার্ভার/ডোমেইন ও <i>"Host Name Unresolved"</i> সমাধান।</td>
<td>🟡 Beg–Int</td>
<td><a href="pkt-files/labs/lesson-04-dns-http-server.pkt"><code>lesson-04.pkt</code></a></td>
</tr>

<tr>
<td><b>০৫</b></td>
<td><a href="lessons/05-vlan.md"><b>🔀 VLAN Configuration ও Isolation</b></a></td>
<td>সুইচকে ভাগ করে VLAN 10 (CSE) ও VLAN 20 (EEE), <code>interface range</code> লজিক এবং প্রমাণ: একই VLAN Ping ✅, ভিন্ন VLAN Ping ❌।</td>
<td>🟡 Intermediate</td>
<td><a href="pkt-files/labs/lesson-05-vlan.pkt"><code>lesson-05.pkt</code></a></td>
</tr>

<tr>
<td><b>০৬</b></td>
<td><a href="lessons/06-trunk-inter-vlan.md"><b>🔗 Trunk Link ও Inter-VLAN Routing</b></a></td>
<td>802.1Q Trunk (অ্যানিমেটেড GIF সহ) + Router-on-a-Stick (<code>G0/0.10</code>, <code>encapsulation dot1Q</code>) দিয়ে ভিন্ন VLAN-এর মধ্যে সফল যোগাযোগ।</td>
<td>🟡 Intermediate</td>
<td><a href="pkt-files/labs/lesson-06-trunk-inter-vlan.pkt"><code>lesson-06.pkt</code></a></td>
</tr>

<tr>
<td><b>০৭</b></td>
<td><a href="lessons/07-switching.md"><b>⚡ Switching: STP · Port Security · EtherChannel</b></a></td>
<td>সুইচের ৩টি কোর প্রযুক্তি — STP Root Bridge ও লুপ প্রতিরোধ, Sticky MAC Port Security (<code>err-disabled</code>) এবং LACP EtherChannel (<code>Po1 SU</code>)।</td>
<td>🟠 Int–Adv</td>
<td><a href="pkt-files/labs/lesson-07-switching.pkt"><code>lesson-07.pkt</code></a></td>
</tr>

<tr>
<td><b>০৮</b></td>
<td><a href="lessons/08-final-project.md"><b>🎓 Final Project — সম্পূর্ণ অফিস নেটওয়ার্ক</b></a></td>
<td><b>Capstone:</b> VLAN + Trunk + Router-on-a-Stick + প্রতি VLAN-এ আলাদা DHCP Pool + DNS + HTTP Web Server — সব একসাথে! 🎉</td>
<td>🔴 Advanced</td>
<td><a href="pkt-files/labs/lesson-08-final-project.pkt"><code>lesson-08.pkt</code></a></td>
</tr>

<tr>
<td><b>০৯</b></td>
<td><a href="lessons/09-real-hardware.md"><b>📷 Real Network Hardware ও Datacenter Rack</b></a></td>
<td>বাস্তব Router (1941/4331), Switch (2960/2950), Hub, T568A/B কেবল পেয়ার, Console, SFP/Fiber, Crimping Kit ও <b>১০-অংশের Datacenter Rack Blueprint</b>!</td>
<td>🟢 সবার জন্য</td>
<td><i>ছবিসহ গাইড</i></td>
</tr>

<tr>
<td><b>১০</b></td>
<td><a href="lessons/10-practice-lab.md"><b>🧪 Practice Lab (১০টি টাস্ক — সমাধানসহ)</b></a></td>
<td>৬টি Simple + ৪টি Small Hard ল্যাব চ্যালেঞ্জ। সমাধান টগলে লুকানো — আগে নিজে চেষ্টা করো, আটকে গেলে খুলে শেখো।</td>
<td>🟢→🟠</td>
<td><i>নিজে বানাবে</i></td>
</tr>

<tr>
<td><b>১১</b></td>
<td><a href="lessons/11-practice-list.md"><b>📝 Practice List (২০টি টাস্ক — সমাধান ছাড়া)</b></a></td>
<td>Basic থেকে ৪৫-মিনিটের Exam Simulation পর্যন্ত ২০টি হোমওয়ার্ক চ্যালেঞ্জ (Progress Tracker সহ)।</td>
<td>🟢→🔴</td>
<td><i>নিজে বানাবে</i></td>
</tr>

<tr>
<td><b>১২</b></td>
<td><a href="lessons/12-problem-solve.md"><b>🛠️ Problem Solve — ৯টি বাস্তব ট্রাবলশুটিং ব্যাংক</b></a></td>
<td>VLAN পোর্ট ভুল, একমুখী রুট, ROAS ব্যর্থতা, DHCP APIPA, <code>err-disabled</code>, Trunk VLAN মিসিং, OSPF Neighbor, SSH RSA ও Laptop Wi-Fi এরর সমাধান!</td>
<td>🟢→🔴</td>
<td><a href="Extras/broken-labs-challenge.md"><code>Broken Pack</code></a></td>
</tr>

<tr>
<td><b>১৩</b></td>
<td><a href="lessons/13-dynamic-routing-ospf.md"><b>🧭 Dynamic Routing — RIPv2 ও Single-Area OSPF</b></a> <code>🆕 v2.5</code></td>
<td>৩টি রাউটারের ত্রিভুজ নেটওয়ার্কে <code>router ospf 1</code>, Wildcard Mask সূত্র, <code>router-id</code>, <code>passive-interface</code> এবং <b>কেবল কেটে অটো Failover পরীক্ষা</b>!</td>
<td>🟠 Intermediate</td>
<td><i>গাইড + CLI</i></td>
</tr>

<tr>
<td><b>১৪</b></td>
<td><a href="lessons/14-wireless-lan.md"><b>📡 Wireless LAN — Home Wi-Fi ও Enterprise WLC</b></a> <code>🆕 v2.5</code></td>
<td>বাসার <code>WRT300N</code> রাউটার (WPA2-PSK), ল্যাপটপে <code>WPC300N</code> মডিউল ট্রিক এবং কর্পোরেট <b><code>Cisco WLC-2504</code> + <code>LAP-PT</code> (CAPWAP)</b> সেটআপ!</td>
<td>🟡→🟠</td>
<td><i>গাইড + GUI</i></td>
</tr>

<tr>
<td><b>১৫</b></td>
<td><a href="lessons/15-ssh-syslog-ntp.md"><b>🔐 SSH Remote Access, Hardening, NTP ও Syslog</b></a> <code>v2.5</code></td>
<td>Telnet বন্ধ করে <code>RSA 2048</code> / <b>SSHv2</b> লগইন (<code>ssh -l admin</code>), পাসওয়ার্ড এনক্রিপশন, <b>NTP</b> ঘড়ি সিঙ্ক ও কেন্দ্রীয় <b>Syslog</b> লগিং!</td>
<td>🟠 Intermediate</td>
<td><i>গাইড + CLI</i></td>
</tr>

<tr>
<td><b>১৬</b></td>
<td><a href="lessons/16-multilayer-switch-svi.md"><b>🔀 Multilayer Switch SVI Inter-VLAN</b></a> <code>🆕 v3.0</code></td>
<td>Cisco 3560-এ <code>ip routing</code> + <code>interface vlan 10/20</code>, দুটি gateway এবং PC0↔PC2 ping; <b>টপোলজি ও প্যাকেট-পথের ২টি SVG</b>।</td>
<td>🟠 Intermediate</td>
<td><i>ছবিসহ build-along; .pkt নেই</i></td>
</tr>

<tr>
<td><b>১৭</b></td>
<td><a href="lessons/17-hsrp-gateway-redundancy.md"><b>🔄 HSRP Virtual Gateway Failover</b></a> <code>🆕 v3.0</code></td>
<td>R1/R2 একই <code>192.168.50.1</code> VIP; R1 পুরো OFF হলে R2 Active, R3 test loopback-এ ফেরত পথ; <b>২টি SVG</b>। বাস্তব Internet নয়।</td>
<td>🔴 Advanced</td>
<td><i>ছবিসহ build-along; .pkt নেই</i></td>
</tr>

<tr>
<td><b>১৮</b></td>
<td><a href="lessons/18-ipv6-slaac-routing.md"><b>🌐 IPv6 + SLAAC + Static/OSPFv3</b></a> <code>🆕 v3.0</code></td>
<td><code>2001:db8::</code> documentation prefix, <code>fe80::</code> link-local, RA/SLAAC; static সরিয়ে OSPFv3 route; <b>২টি SVG</b>।</td>
<td>🔴 Advanced</td>
<td><i>ছবিসহ build-along; .pkt নেই</i></td>
</tr>
</table>

---

<a id="extras"></a>

## 📦 এক্সট্রা প্র্যাকটিক্যাল ল্যাবসমূহ (`Extras/`)

মূল পাঠ্যক্রমের পাশাপাশি বাস্তব সার্ভার, টপোলজি, ফোন ও Layer-2 Security নিয়ে **৮টি বিশেষ ল্যাব**। নতুন ০৭–০৮-এর `.pkt` নেই; ছবির পাশে CLI/IP table দিয়ে নিজে বানাও:

| # | ল্যাব গাইড | প্রোটোকল / বিষয় | `.pkt` / স্ক্রিপ্ট |
| :---: | :--- | :--- | :--- |
| **০১** | [🌐 **FTP Server Configuration Lab**](Extras/ftp-server-lab.md) | TCP Port `21`/`20`, ইউজার পারমিশন (`RWDNL`), `put`/`get` ফাইল ট্রান্সফার | [`FTP-Server.pkt`](pkt-files/practice/FTP-Server.pkt) |
| **০২** | [📧 **Email Server Configuration Lab**](Extras/email-server-lab.md) | Inter-Subnet `SMTP` (Port 25) ও `POP3` (Port 110) ইমেইল আদান-প্রদান | [`Email-Server.pkt`](pkt-files/practice/Email-Server.pkt) |
| **০৩** | [🖨️ **Office Shared Printer Network Lab**](Extras/office-shared-printer-lab.md) | অফিস DHCP LAN + `excluded-address` + Static IP নেটওয়ার্ক প্রিন্টার | [`office-shared-printer-network.pkt`](pkt-files/practice/office-shared-printer-network.pkt) |
| **০৪** | [🧮 **IP Subnet Tester Lab**](Extras/ip-subnet-tester-lab.md) | `/24` বনাম `/26` সাবনেট সীমানা ও নিষিদ্ধ Broadcast/Network IP পরীক্ষা | [`ip-subnet-tester.pkt`](pkt-files/practice/ip-subnet-tester.pkt) |
| **০৫** | [🕸️ **6 Network Topologies Visual Guide**](Extras/network-topologies-lab.md) | Bus, Star, Ring, Mesh ($\frac{N(N-1)}{2}$), Tree ও Hybrid — Simulation পরীক্ষা | [`pkt-files/topologies/*.pkt`](pkt-files/README.md) |
| **০৬** | [🔧 **Broken Network Detective Challenge**](Extras/broken-labs-challenge.md) `v2.5` | ৬টি রহস্যময় ভাঙা নেটওয়ার্কে `show` কমান্ড চালিয়ে লুকানো বাগ ধরা ও মেরামত! | [`troubleshooting/*.ios`](pkt-files/troubleshooting/README.md) |
| **০৭** | [☎️ **VoIP IP Telephony**](Extras/voip-ip-telephony-lab.md) `🆕 v3.0` | 2811 CME + Voice VLAN 20 + DHCP option 150 → দুটি 7960-তে `1001↔1002` ডায়াল; ২টি ছবি | *ছবিসহ গাইড + CLI; `.pkt` নেই* |
| **০৮** | [🛡️ **DHCP Snooping + DAI**](Extras/dhcp-snooping-dai-lab.md) `🆕 v3.0` | বৈধ/rogue DHCP, binding, DAI; **Packet Tracer DAI filtering অনিশ্চিত**; ২টি ছবি | *ছবিসহ গাইড + CLI; `.pkt` নেই* |

---

<a id="books"></a>

## 📖 বাংলা নেটওয়ার্কিং ই-বুক ও রেফারেন্স লাইব্রেরি (`reference/`)

| রিসোর্স | বিবরণ | অনলাইনে পড়ো | PDF ডাউনলোড |
| :--- | :--- | :---: | :---: |
| **[⚡ Cisco CLI Command Cheat-Sheet](reference/cli-command-cheatsheet.md)** | সব লেসনের কমান্ড, CLI Shortcut নিয়ম, OSPF/RIP, SSH, ACL/NAT এবং **কমন IOS Error সমাধান** এক পাতায়! | [📄 **পড়ো**](reference/cli-command-cheatsheet.md) | — |
| **[📘 Practical Networking: 30 Essential Commands](reference/MaksDev-Practical-Networking.md)** | Linux, Windows ও macOS-এর ৩০টি অপরিহার্য নেটওয়ার্কিং কমান্ড (`ping`, `mtr`, `dig`, `nmap`, `ssh`, `tcpdump`, `wireshark`, `iptables`...) — প্রতিটির ৫টি উদাহরণসহ পূর্ণাঙ্গ বাংলা বই! | [📄 **পড়ো**](reference/MaksDev-Practical-Networking.md) | [📥 **PDF**](reference/MaksDev-Practical-Networking.pdf) |
| **[📕 OSI: From Search to Screen (Illustrated)](reference/OSI-Illustrated.md)** | ব্রাউজারে সার্চ লেখা থেকে স্ক্রিনে পেজ আসা পর্যন্ত ৭টি লেয়ারের পূর্ণ গল্প — ২৪টি অধ্যায় ও ৬টি কাস্টম SVG ভেক্টর ডায়াগ্রামসহ! | [📄 **পড়ো**](reference/OSI-Illustrated.md) | [📥 **PDF**](reference/OSI-Illustrated.pdf) |

---

<a id="scripts"></a>

## 🛠️ Python CLI অটোমেশন ও ওয়েব/মিডিয়া টুল (`scripts/` · `v4.0`)

**১০টি script:** আগের ৬টি CLI টুল ও নতুন [v4 capstone generator](scripts/capstone_config_generator.py) Python 3.10+ standard library দিয়ে চলে; ৩টি English/GIF/portal tool ও সাইটের জন্য [ঐচ্ছিক docs dependencies](requirements-docs.txt) (Python 3.11+) লাগবে। v4 generator [`plan.json`](capstone/plan.json) থেকে **৯টি পৃথক IOS study config + ২টি SVG** বানায়, `.pkt` নয়; `--check` বাস্তব Cisco IOS/PT test নয়। বিস্তারিত: **[`scripts/README.md`](scripts/README.md)**।

```bash
# ১. 🧮 যেকোনো IP/Subnet বিশ্লেষণ অথবা স্বয়ংক্রিয় VLSM অ্যাড্রেস প্ল্যান তৈরি করো!
python3 scripts/subnet_calculator.py 192.168.1.65/26
python3 scripts/subnet_calculator.py --vlsm 192.168.10.0/24 --departments "CSE:55,EEE:25,Admin:10,WAN:2"

# ২. ⚡ ১৯টি IOS preset; Phase 3-তে একবারে এক ডিভাইসের --role বেছে নাও!
python3 scripts/ios_config_generator.py --list
python3 scripts/ios_config_generator.py svi-switch
python3 scripts/ios_config_generator.py hsrp --role R1
python3 scripts/ios_config_generator.py ipv6-static --role R2
python3 scripts/ios_config_generator.py voip-cme --role SW1

# ৩. 🎯 ৮৬টি আসল প্রশ্ন ও ২২টি CLI ফ্ল্যাশকার্ড পরীক্ষা!
python3 scripts/quiz_trainer.py --track practical --lesson 18 --count 3
python3 scripts/quiz_trainer.py --mode cli --count 5

# ৪. ✍️ ভবিষ্যৎ লেসন/Extra Lab-এর খসড়া বানাও; লোকাল ছবি পরে অবশ্যই যোগ করবে!
python3 scripts/lab_writer.py lesson --num 19 --slug campus-backup --title "Campus Backup Routing"

# ৫. 🖼️ আগের ৫৬টি SVG + v4-এর ২টি SVG ও নয়টি role config যাচাই করো
python3 scripts/diagram_generator.py --check
python3 scripts/capstone_config_generator.py --check
python3 scripts/capstone_config_generator.py --role HQ1  # শুধু HQ1-এর study snippet

# ৬. 🩺 সব ৯৬টি Markdown-এর ছবি/লিংক ও offline tests যাচাই!
python3 scripts/repo_doctor.py --strict
python3 -m unittest discover -s tests -p 'test_*.py' -v

# ৭–৯. 🌐 English, 🎞️ ৩০-সেকেন্ড GIF, 🖥️ পোর্টাল (Python 3.11+; optional dependency)
python3 -m pip install -r requirements-docs.txt
python3 scripts/english_track_generator.py --check
python3 scripts/gif_walkthrough_generator.py --check
python3 scripts/portal_docs.py
python3 -m mkdocs build --strict -f mkdocs.yml
```

---

<a id="path"></a>

## 🗺️ ভিজ্যুয়াল লার্নিং ম্যাপ ও পূর্ণাঙ্গ রোডম্যাপ

1. **Foundation:** CCNA ০১–০৬, Router CLI, Static Routing ও hardware।
2. **Services:** DHCP, DNS, HTTP এবং FTP, Email ও Printer labs।
3. **Switching:** VLAN, Trunk, Inter-VLAN Routing, STP ও EtherChannel।
4. **Core ও Capstone:** OSPF, Wireless, SSH এবং office ও university projects।

**মূল ৩০ দিন শেষ?** [দিন ৩১–৩৫-এর ঐচ্ছিক Phase 3](ROADMAP.md#student-roadmap)-এ **SVI → HSRP → IPv6 → VoIP → DHCP Snooping/DAI** এগোও। এরপর [v4.0 Mega ISP + Multi-Campus build-along](capstone/README.md)-এ চার WAN ও ISP test network নিজে বানিয়ে [খালি worksheet](capstone/VERIFICATION.md)-এ বাস্তব ফল রাখো। নতুন `.pkt` আগে থেকে দেওয়া নেই।

👉 **৩০ দিনের দৈনিক স্টাডি রুটিন, CCNA 200-301 বিষয় ম্যাপিং এবং সম্পন্ন Phase 3-এর গাইড খুলতে দেখো:**
### 🗺️ [**পূর্ণাঙ্গ রোডম্যাপ দেখো (`ROADMAP.md`) ➡**](ROADMAP.md)

---

<a id="structure"></a>

## 🗂️ ফাইল স্ট্রাকচার (Repository Architecture `v4.0`)

```text
Cisco-Packet-Tracer-Lab/
├── README.md · ROADMAP.md · CONTRIBUTING.md · RENAME-MAP.md
├── PORTAL.md · GIF-CATALOG.md · mkdocs.yml · requirements-docs.txt
├── capstone/                       ← v4 বাংলা guide + plan.json + ৯ configs + খালি worksheet
├── lessons/                        ← মূল ১৮টি বাংলা practical; প্রতিটিতে SVG + GIF
├── ccna-fundamentals/              ← ৯টি বাংলা CCNA অধ্যায় (৬৮টি original quiz)
├── Extras/                         ← ৮টি বাংলা Extra Lab; প্রতিটিতে SVG + GIF
├── en/                             ← ৩৫টি English adaptation + ৪টি index + v4 capstone
│   ├── lessons/                     ← ১৮টি English practical
│   ├── ccna-fundamentals/           ← ৯টি English theory
│   ├── Extras/                      ← ৮টি English Extra Lab
│   ├── capstone/                    ← v4 English build-along
│   └── *.yml                        ← আগের ৩৫টি adaptation-এর curated source
├── assets/
│   ├── diagrams/                    ← ৫৮টি SVG + browsable gallery index
│   └── gifs/                        ← ২৬টি ৩০-সেকেন্ড GIF + manifest.json
├── pkt-files/                       ← আগের ১৮টি .pkt + ৬টি .ios; v4-এ নতুন .pkt নেই
│   ├── topologies/                  ← ৬টি .pkt-র নিজস্ব index
│   └── capstone/                    ← নিজের .pkt বানানো/সংরক্ষণের নিয়ম
├── reference/                       ← চিট-শিট + ২টি বাংলা বই (PDF/MD)
├── portal/assets/css/portal.css    ← Material theme-এর লোকাল style
├── scripts/                         ← ১০টি script, v4 plan/config/SVG generator-সহ
├── tests/                           ← v3.0/v3.5/v4.0 offline regression tests
└── .github/workflows/              ← রিপো audit + Pages-ready docs build/deploy

Generated build/docs + build/site Git-এ রাখা হয় না; মূল .md/SVG/GIF/config-ই source।
```

---

<a id="contribute"></a>

## 🤝 অবদান রাখো (Contribute)

নতুন ল্যাব, ট্রাবলশুটিং কেস বা বানান সংশোধন পাঠাতে চাও? আমাদের **[🤝 Contributing Guide (`CONTRIBUTING.md`)](CONTRIBUTING.md)** দেখো — `lab_writer.py` ও `repo_doctor.py` ব্যবহার করে মাত্র কয়েক মিনিটেই PR প্রস্তুত করতে পারবে! পুরনো ফাইলের নাম ও `v2.0`–`v4.0` চেঞ্জলগ দেখতে খোলো **[📁 Rename Map ও Changelog (`RENAME-MAP.md`)](RENAME-MAP.md)**।

---

<div align="center">

**Created & Maintained for Bangla Networking Learners 🇧🇩**

README পরিমার্জনায় সহায়তা: **Arena.ai Agent**

**⭐ রিপোজিটরিটি উপকারে এলে একটি Star দিতে ভুলবে না — তোমার একটি Star আমাদের নতুন লেসন লিখতে উৎসাহ দেয়!**

*Happy Networking! 🌐🚀*

</div>
