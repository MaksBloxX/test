Language: **বাংলা (Default)** | [Switch to English](../../en/course/08-enterprise-capstone/29-capstone-services-failover.md)

# ২৯. Enterprise Capstone: Services, Security ও Failover

**মডিউল:** ০৮ — Enterprise Capstone<br>
**সময়:** আনুমানিক ৩–৫ ঘণ্টা, build ও troubleshooting অনুযায়ী বেশি হতে পারে<br>
**পূর্বশর্ত:** [Capstone design ও baseline](28-enterprise-capstone-design.md)<br>
**রিসোর্স:** [মূল capstone](../../capstone/README.md), [device configs](../../labs/configs/capstone/HQ1.txt), [verification worksheet](../../capstone/VERIFICATION.md)। নিজের তৈরি baseline `.pkt` ব্যবহার করুন।

## শেখার লক্ষ্য

- DMZ-তে DNS, HTTP, email ও FTP configure করে service অনুযায়ী পরীক্ষা করা।
- BR2 Wi-Fi ACL, voice DHCP ও CME registration-এর ভূমিকা ব্যাখ্যা করা।
- NAT/PAT ও static TCP mapping আলাদা করে যাচাই করা।
- HQ1 সম্পূর্ণ বন্ধ করে HSRP, branch default এবং নতুন NAT flow পরীক্ষা করা।

## ১. Service path বোঝা

```text
BR1-PC -- BR1 -- private OSPF WAN -- HQ gateway -- DMZ DNS / WEB / MAIL / FTP
BR2 laptop -- WRT LAN/AP -- VLAN 30 -- BR2 inbound ACL -- private WAN -- DMZ
HQ phone -- voice VLAN 20 -- CME (option 150)       EXT-PC -- test ISP -- HQ PAT
```

এই কাজ শুধু বিচ্ছিন্ন simulator lab-এ করুন। প্রথমে অধ্যায় ২৮-এর link, OSPF ও HSRP baseline test করে `.pkt`-র copy রাখুন। Source config আগে পড়ুন: role file-এ ACL ও NAT সহ সম্পূর্ণ config রয়েছে। UI, feature ও command আপনার Packet Tracer version-এ ভিন্ন হতে পারে। নিচের সব ফল **প্রত্যাশিত**, বাস্তবে চালিয়ে evidence না পাওয়া পর্যন্ত pass নয়।

## ২. চারটি server ও application test

চারটি আলাদা Server-PT HQ-SW Fa0/5–8-এ plan অনুযায়ী লাগান। প্রত্যেকটির mask `255.255.255.0`, gateway `10.10.40.1` ও DNS `10.10.40.10`।

| Server | IP | Services tab-এ কাজ | প্রকৃত যাচাই |
| --- | --- | --- | --- |
| DNS | `10.10.40.10` | DNS On; `www.campus.lab` → `10.10.40.20`, `mail.campus.lab` → `10.10.40.30`, `ftp.campus.lab` → `10.10.40.40` A record | BR1-PC-র DNS সেটিং এবং নাম বনাম IP দিয়ে access তুলনা করুন। |
| WEB | `10.10.40.20` | HTTP On; শনাক্তযোগ্য lab-only page | BR1-PC browser-এ `http://10.10.40.20`, পরে `http://www.campus.lab`। |
| MAIL | `10.10.40.30` | SMTP/POP3 On; domain `campus.lab`; `hq` ও `br1` lab account | BR1 E-Mail client থেকে `br1@campus.lab` → `hq@campus.lab` পাঠিয়ে HQ client-এ Receive ও Inbox দেখুন। |
| FTP | `10.10.40.40` | FTP On; lab user ও প্রয়োজনীয় permission | BR2 wired PC-তে test file তৈরি, `ftp 10.10.40.40`, login, `dir`, `put` ও `get`। |

BR1-PC `10.20.10.10/24`, gateway `10.20.10.1`, DNS `10.10.40.10`; HQ-PC `10.10.10.11/24`, gateway `10.10.10.1`, একই DNS। Email client-এ নিজ নিজ address/user ও lab-only password দিন; incoming POP3 এবং outgoing SMTP server `10.10.40.30`। শুধু server ping বা message পাঠানোই যথাক্রমে HTTP বা mail delivery প্রমাণ করে না। FTP ও POP3 এই lab-এ plaintext; production-এর নিরাপদ design নয়।

## ৩. Wireless, ACL ও voice

**Wireless:** BR2-SW Fa0/2 থেকে WRT300N-এর **Ethernet 1 LAN port**-এ সংযোগ দিন, Internet port নয়। WRT LAN `10.30.30.2/24`, DHCP off, SSID `BR2-Study`, WPA2-PSK ও নিজের lab-only passphrase দিন। Laptop-এ একই SSID/PSK, `10.30.30.50/24`, gateway `10.30.30.1`, DNS `10.10.40.10` দিন। এটি অতিরিক্ত NAT router নয়, LAN-side access point।

**ACL:** BR2-র `BR2_WIFI_IN` VLAN 30 subinterface-এ inbound। এটি Wi-Fi থেকে HQ admin subnet নিষিদ্ধ করে, DMZ DNS-এ UDP/TCP 53 ও WEB-এ TCP 80 অনুমতি দেয় এবং DMZ-র অন্য traffic deny করে। এর পর অন্য destination-এ permit আছে—এটিকে সর্বত্র deny-all ভাববেন না। BR1/BR2 data subnet থেকে HQ admin-এও deny আছে। নিচের ফল endpoint configuration ও routing ঠিক থাকলে প্রত্যাশিত:

| Source → destination | Expected | প্রমাণ |
| --- | --- | --- |
| BR1 ও BR2 wired PC → HQ admin `10.10.99.10` | Deny | দুই branch-এ `show access-lists`; deny counter এবং অন্য reachable destination তুলনা। |
| HQ data PC → HQ admin | Allow | Ping; branch inbound ACL এই source path-এ নেই। |
| BR2 Wi-Fi → `www.campus.lab` | Allow DNS ও HTTP | Browser page; `show access-lists` permit counter। |
| BR2 Wi-Fi → DMZ web IP ping বা FTP | Deny | ICMP/FTP test ও deny counter; HTTP চললেও ping fail বিরোধ নয়। |

ACL routed interface দিয়ে যাওয়া traffic দেখে; একই VLAN-এর সরাসরি Layer 2 traffic আটকায় না। Counter অন্য traffic-এও বাড়তে পারে, তাই test-এর আগে ও পরে লক্ষ্যভিত্তিক তুলনা করুন।

**Voice:** HQ-SW Fa0/4 → CME 2811 Fa0/0 access VLAN 20; HQ phones Fa0/2–3, data access 10 ও voice 20। ফোনে প্রয়োজনে power adapter দিন। [CME config](../../labs/configs/capstone/CME.txt) পড়ে মিলে গেলে CME-তে প্রয়োগ করুন। Voice pool-এর gateway `10.10.20.1` (HSRP), DHCP option 150 `10.10.20.10` (CME)—দুটি ভিন্ন address। `show ip dhcp binding` ও phone screen-এ প্রকৃত extension পরীক্ষা করুন; যে ফোনে `1001` আছে সেখান থেকে `1002` ডায়াল করে ring/answer পরীক্ষা করুন। Lease পাওয়া মানেই registration বা call success নয়। BR1 phone ও remote registration ঐচ্ছিক, simulator-এ আলাদা যাচাই দরকার।

## ৪. NAT ও বাইরের test segment

HQ1 ও HQ2-র নিজস্ব ISP-facing address যথাক্রমে `198.51.100.1` ও `198.51.100.5`। HQ1 config-এ private `10.0.0.0/8` source-এর জন্য `ip nat inside source list 1 interface GigabitEthernet0/1 overload` রয়েছে। HQ1-এ TCP/80 static mapping WEB `10.10.40.20:80` → `198.51.100.1:80`; HQ2-তে আলাদা `.5` mapping। NAT inside/outside চিহ্ন ও default route নিজ নিজ role config-এ মিলিয়ে দেখুন।

1. HQ বা BR1 wired PC থেকে test ISP loopback `192.0.2.100` ping করুন। HQ1-এ `show ip nat translations` এবং `show ip nat statistics` দেখে নতুন translation-এর source মিলান। এটি বাস্তব Internet test নয়।
2. EXT-PC `203.0.113.10/24`, gateway `203.0.113.1` থেকে browser-এ `http://198.51.100.1` পরীক্ষা করুন যখন HQ1 active। সরাসরি private `10.10.40.20` ping প্রত্যাশিত নয়; ISP-তে private route যোগ করে ভুল ঢাকবেন না।
3. শুধু WEB TCP/80 publish করা হয়েছে; DNS, mail বা FTP external publishing দাবি করবেন না। স্বাভাবিক অবস্থায় `.5` দিয়ে inbound traffic asymmetric return/NAT-এর কারণে ব্যর্থ হতে পারে; দুই address একসঙ্গে কাজ করবে ধরে নেবেন না।

## ৫. Controlled HQ1 failure ও recovery

1. প্রথমে normal অবস্থায় `show standby brief`, `show ip ospf neighbor`, BR1/BR2-তে `show ip route 0.0.0.0`, HQ1-এ NAT translation এবং উপরের application test worksheet-এ রেকর্ড করুন।
2. কেবল isolated lab-এ HQ1-এর **পুরো power off** করুন, শুধু একটি HQ interface shutdown নয়। Convergence-এর জন্য অপেক্ষা করুন। HQ2-তে `show standby brief`, branch-এ `show ip route 0.0.0.0` এবং HQ2-তে নতুন flow-এর `show ip nat translations` চালান।
3. প্রত্যাশিত: HQ2 HQ VLAN-এ Active; BR1/BR2 floating default যথাক্রমে `10.255.12.1`/`10.255.22.1` ব্যবহার করে; নতুন outbound flow HQ2-এর `.5` address-এ translate হয়। EXT-PC থেকে **নতুন** browser request `http://198.51.100.5` পরীক্ষা করুন; `.1` তখন down। একই public IP স্বয়ংক্রিয়ভাবে HQ2-তে স্থানান্তর হয় না।
4. HQ1 power on করুন, convergence ও preemption-এর পর HSRP, route এবং নতুন session দিয়ে service retest করুন। পুরোনো NAT session ভেঙে যেতে পারে। ISP, HQ-SW বা DMZ server-এর failure এই design নিজে সমাধান করে না; upstream-only failure-ও floating default trigger করবে এমন নিশ্চয়তা নেই।

## ৬. Evidence ও troubleshooting

প্রতি test-এ source, destination/protocol, expected, actual, timestamp এবং সংশ্লিষ্ট `show` output [worksheet](../../capstone/VERIFICATION.md)-এ লিখুন। Failed হলে cable/interface → VLAN/trunk → IP/gateway → OSPF/route → ACL/NAT → application ক্রমে পরীক্ষা করুন। উদাহরণ: phone-এ IP কিন্তু DN না থাকলে option 150, CME ও phone screen দেখুন; Wi-Fi-তে name fail হলে SSID, client DNS ও ACL counters দেখুন। Packet Tracer-এ এই lab এখানে চালানো হয়নি; source-এর প্রত্যাশা সফল পর্যবেক্ষণ নয়।

## ৭. কুইজ

<details><summary>১. Option 150 ও voice gateway কি একই IP?</summary>

না; এখানে option 150 হলো CME `10.10.20.10`, gateway হলো HSRP `10.10.20.1`।
</details>
<details><summary>২. Wi-Fi থেকে web চলে কিন্তু web IP ping ব্যর্থ কেন হতে পারে?</summary>

ACL HTTP ও DNS অনুমতি দেয় কিন্তু DMZ-তে ICMP permit করে না।
</details>
<details><summary>৩. PAT ও static TCP mapping-এর পার্থক্য কী?</summary>

PAT একাধিক inside source-কে outside address/port-এ অনুবাদ করতে পারে; static mapping নির্দিষ্ট outside TCP port-কে নির্দিষ্ট inside service-এ পাঠায়।
</details>
<details><summary>৪. HQ1 বন্ধ হলে WEB-এর একই public IP কি HQ2 পায়?</summary>

না; এই lab-এ HQ2-র আলাদা `.5` test address ব্যবহার করতে হয়।
</details>
<details><summary>৫. DHCP lease পেলেই কি phone call প্রমাণিত?</summary>

না; registration ও ring/answer আলাদাভাবে পরীক্ষা করতে হয়।
</details>

[← আগের অধ্যায়](28-enterprise-capstone-design.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](30-final-assessment.md)
