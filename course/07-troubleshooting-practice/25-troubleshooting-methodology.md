Language: **বাংলা (Default)** | [Switch to English](../../en/course/07-troubleshooting-practice/25-troubleshooting-methodology.md)

# ২৫. Network Troubleshooting পদ্ধতি

**মডিউল:** ০৭ — Troubleshooting ও Practice  
**সময়:** প্রায় ১২০ মিনিট  
**পূর্বশর্ত:** [IPv4](../02-ipv4-subnetting/05-ipv4-addressing.md), [VLAN](../04-switching-l2-security/12-vlan-fundamentals.md), [Routing](../05-routing-redundancy-ipv6/17-static-default-routing.md)  
**ল্যাব ফাইল:** নিচের lab নিজে তৈরি করুন; অতিরিক্ত fault script [troubleshooting files](../../pkt-files/troubleshooting/README.md)-এ আছে।

## শেখার লক্ষ্য

- উপসর্গ থেকে পরীক্ষা, কারণ, সমাধান ও পুনরায় যাচাই পর্যন্ত একটি পদ্ধতি অনুসরণ করা।
- Device role অনুযায়ী PC, switch ও router-এর command বাছাই করা।
- ভুল gateway ও routing failure আলাদা করে শনাক্ত করা।
- VLAN, DHCP, STP, OSPF, SSH ও wireless-এর সাধারণ উপসর্গ বিশ্লেষণ করা।

## ১. অনুমান নয়, প্রমাণ

প্রথমে **কী কাজ করছে না, কখন থেকে, কারা প্রভাবিত এবং কী কাজ করছে** লিখুন। নকশা ও সাম্প্রতিক পরিবর্তন দেখুন। তারপর সম্ভাব্য কারণ বেছে একটি নিরাপদ পরীক্ষা করুন; ফল থেকে কারণ সংকুচিত করে অনুমোদিত ছোট পরিবর্তন করুন। শেষে একই পরীক্ষা ও সংশ্লিষ্ট অন্য service পুনরায় যাচাই করে ফল ও rollback নথিবদ্ধ করুন।

```text
উপসর্গ ও পরিধি -> বর্তমান প্রমাণ -> সম্ভাব্য কারণ -> একটি পরীক্ষা
       -> অনুমোদিত সংশোধন -> পুনরায় পরীক্ষা -> নথি / rollback
```

Bottom-up পদ্ধতিতে power/cable/port → VLAN → IP/mask/gateway → route → DNS/service পরীক্ষা করা যায়। একটি ping ব্যর্থতা একা router বা server নষ্ট প্রমাণ করে না: firewall ICMP আটকাতেও পারে। পরিবর্তন করার আগে scope, অনুমতি ও বর্তমান configuration সংরক্ষণ করুন।

## ২. কোন command কোথায়?

| কোথায় | Command | কী দেখবেন |
| --- | --- | --- |
| PC command prompt | `ipconfig` | IP, mask, gateway; সমর্থিত হলে `ipconfig /all`-এ আরও তথ্য |
| PC বা router | `ping <address>` | নির্দিষ্ট destination-এর ICMP reachability; প্রথম packet ARP-এ timeout হতে পারে |
| PC | `tracert <address>` | পথের hop সম্পর্কে ইঙ্গিত; filtered hop মানেই link down নয় |
| PC | `arp -a` | স্থানীয় IPv4-to-MAC cache |
| Router / multilayer switch | `show ip interface brief` | IP ও interface status/protocol |
| Router / multilayer switch | `show ip route` | connected, static ও শেখা route |
| Switch | `show vlan brief`, `show interfaces trunk` | VLAN membership ও trunk state/allowed VLAN |
| Switch | `show mac address-table dynamic` | শেখা MAC, VLAN ও port |

`show running-config` configuration বোঝাতে সাহায্য করে, তবে secret ও অন্যান্য সংবেদনশীল তথ্য থাকতে পারে। Diagnostic command-এর নাম/সমর্থন model, IOS ও Packet Tracer version অনুযায়ী বদলাতে পারে।

## ৩. Lab: ভুল default gateway শনাক্ত

একটি 1941 router, দুটি switch এবং দুটি PC নিন। Router G0/0 → SW1 → PC-A এবং router G0/1 → SW2 → PC-B যুক্ত করুন। Interface নাম model-এর সঙ্গে মিলিয়ে নিন।

```text
PC-A .10 -- SW1 -- .1 G0/0 [R1] G0/1 .1 -- SW2 -- PC-B .10
   192.168.10.0/24                              192.168.20.0/24
```

| Device | IP / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| R1 G0/1 | `192.168.20.1 / 255.255.255.0` | — |
| PC-A | `192.168.10.10 / 255.255.255.0` | প্রথমে ইচ্ছাকৃত ভুল `192.168.10.254` |
| PC-B | `192.168.20.10 / 255.255.255.0` | `192.168.20.1` |

### Router configuration

বিচ্ছিন্ন lab-এ router CLI-এর user EXEC থেকে:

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
end
show ip interface brief
show ip route
```

PC-দুটিতে **Desktop → IP Configuration**-এ table-এর address বসান। `.254` শুধু lab fault; ওই address-এ কোনো gateway বসাবেন না। Router-এ দুই interface `up/up` ও দুই connected network থাকা প্রত্যাশিত।

### পরীক্ষা ও সংশোধন

1. PC-A command prompt-এ `ipconfig` লিখে gateway রেকর্ড করুন; `ping 192.168.10.1` দিয়ে স্থানীয় router interface এবং `ping 192.168.20.10` দিয়ে remote PC পরীক্ষা করুন। একই subnet-এর `.1` ping চলতে পারে, কিন্তু ভুল gateway-র কারণে remote ping ব্যর্থ হওয়ার কথা। প্রথম packet ARP-এ timeout হলে পুনরায় চেষ্টা করুন।
2. Router-এ `show ip route` দেখে দুটি connected subnet আছে কি না নিশ্চিত করুন; এই এক-router topology-তে static route প্রয়োজন নেই। PC-B-র gateway-ও পরীক্ষা করুন।
3. PC-A-তে default gateway `192.168.10.1` করুন; অন্য address বদলাবেন না। আবার দুই দিক থেকে PC-A ↔ PC-B ping চালান। আগে/পরে `ipconfig`, route ও ping-এর ফল লিখুন।
4. পরিবর্তনের পরও ব্যর্থ হলে port status, mask, cable, duplicate IP ও ACL/policy দেখুন। Lab-এর test নিজে না চালালে সফল বলে নথিবদ্ধ করবেন না।

## ৪. সমস্যা-ব্যাংক: লক্ষণ থেকে পরীক্ষা

| লক্ষণ | প্রথমে কী দেখবেন | পরবর্তী কাজ |
| --- | --- | --- |
| VLAN 20-তে ভুল port | `show vlan brief`, port map | সঠিক port-এ পরিকল্পিত access VLAN দিন; পরিবর্তনের প্রভাব দেখুন। |
| Static routing-এ একদিকে ping | দুই router-এ `show ip route`, PC gateway | Forward ও return route এবং next hop মিলিয়ে দেখুন। |
| ROAS inter-VLAN ping ব্যর্থ | `show interfaces trunk`, router interface/subinterface ও gateway | Allowed VLAN, dot1Q tag, parent `no shutdown` যাচাই করুন। |
| DHCP client-এ `169.254.x.x` | Link/VLAN, pool, `show ip dhcp binding` | DHCP reachability ও remote server হলে relay পরীক্ষা করুন। |
| Port `err-disabled` | `show port-security interface ...`, log ও secure MAC | Violation কারণ ঠিক করে অনুমোদিত recovery করুন। |
| নতুন VLAN trunk পেরোয় না | উভয় switch-এ `show vlan brief` ও `show interfaces trunk` | VLAN existence, allowed/forwarding list ও STP state মিলিয়ে দেখুন। |
| OSPF neighbor খালি | `show ip ospf neighbor`, interface, area | IP/mask, network statement ও transit interface passive কি না দেখুন। |
| SSH login/key ব্যর্থ | `show ip ssh`, local user, VTY ও reachability | Hostname/domain, RSA support এবং `login local`/SSH policy দেখুন। |
| Laptop wireless module বসে না | Packet Tracer Physical tab-এ power | Compatible module বসানোর আগে simulator laptop power off করুন। |

আরও বিস্তৃত command ও scenario [বাংলা troubleshooting bank](../../lessons/12-problem-solve.md) এবং [CCNA troubleshooting guide](../../ccna-fundamentals/08-troubleshooting.md)-এ সংরক্ষিত আছে। এগুলো না মুছে migration চলাকালে reference হিসেবে ব্যবহার করুন।

## অতিরিক্ত অনুশীলন: evidence-driven incident record

উপরের ভুল-gateway lab ব্যবহার করে ফল শুধু নিজের test-এর পরে লিখুন। একটি সম্ভাব্য বিশ্লেষণ নিচে, কিন্তু **Observed** অংশ নিজে পূরণ করতে হবে:

| ধাপ | প্রশ্ন / প্রমাণ | Expected বনাম actual লিখুন |
| --- | --- | --- |
| Scope | PC-A local gateway ও PC-B remote destination; কে প্রভাবিত? | Source, destination, সময় ও actual ফল |
| Physical / link | Cable, `show ip interface brief`, switch port | Interface state ও model অনুযায়ী output |
| Local addressing | PC-A `ipconfig`, local gateway ping | IP/mask/gateway ও local ping ফল |
| Route ও return | R1 `show ip route`, PC-B gateway | Connected routes ও reverse path |
| Hypothesis | PC-A-র `.254` gateway ভুল হতে পারে | কেন local এবং remote ফল আলাদা, সেটির ব্যাখ্যা |
| Correction / rollback | শুধু PC-A gateway `.1`; আগের মান নোট | অনুমোদিত পরিবর্তন, একই test পুনরায় ফল |

একটি ফল অন্যটিকে প্রমাণ করে না: router interface up থাকলেও PC-র gateway ভুল হতে পারে; gateway ping চললেও DNS বা HTTP চলবে এমন নয়। একটি failure-এ একসঙ্গে সব পরিবর্তন না করে আগে baseline, তারপর একটি hypothesis/test/পরিবর্তন রাখুন। Logs বা running configuration শেয়ারের আগে secret ও ব্যক্তিগত তথ্য সরান। এটি worksheet, সম্পন্ন simulator test-এর দাবি নয়।

## ৫. কুইজ

<details><summary>১. Remote ping ফেল করলে প্রথম কাজ কী?</summary>

উপসর্গ ও পরিধি নির্ধারণ করে প্রমাণ সংগ্রহ; কারণ না জেনে configuration বদলানো নয়।
</details>
<details><summary>২. ভুল default gateway থাকলেও একই subnet-এর ping কেন চলতে পারে?</summary>

Local destination-এর জন্য host সাধারণত gateway নয়, destination-এর MAC ব্যবহার করে।
</details>
<details><summary>৩. Route table দেখতে কোন command?</summary>

Router-এ `show ip route`।
</details>
<details><summary>৪. `169.254.x.x` কী ইঙ্গিত দিতে পারে?</summary>

কিছু client DHCP না পেয়ে IPv4 link-local address ব্যবহার করছে; প্রকৃত কারণ আলাদা পরীক্ষা করতে হবে।
</details>
<details><summary>৫. `err-disabled` port পুনরায় চালুর আগে কী দরকার?</summary>

Violation-এর কারণ শনাক্ত ও সমাধান এবং অনুমোদিত recovery plan।
</details>

[← আগের অধ্যায়](../06-security-mgmt-wireless-voip/24-voip-ip-telephony.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](26-practice-lab-guide.md)
