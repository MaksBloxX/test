Language: **বাংলা (Default)** | [Switch to English](../../en/course/03-cli-core-services/11-ftp-email-shared-printer.md)

# ১১. FTP, Email ও Shared Printer

**মডিউল:** ০৩ — Cisco CLI ও Core Services  
**সময়:** প্রায় ১২০ মিনিট  
**পূর্বশর্ত:** [DNS ও HTTP Server](10-dns-http-server.md)  
**ল্যাব ফাইল:** [FTP](../../labs/pkt/practice/FTP-Server.pkt) · [Email](../../labs/pkt/practice/Email-Server.pkt) · [Printer](../../labs/pkt/practice/office-shared-printer-network.pkt)। নিচের সমন্বিত lab চাইলে নিজে তৈরি করুন; প্রস্তুত ফাইলের address plan আলাদা হতে পারে।

## শেখার লক্ষ্য

- FTP, SMTP, POP3 ও network printer-এর কাজ আলাদা করা।
- দুটি subnet-এর মধ্যে router দিয়ে যোগাযোগ তৈরি করা।
- FTP upload/download ও email send/receive পরীক্ষা করা।
- DHCP client ও static printer-এর address সংঘর্ষ এড়ানো।
- Connectivity এবং application service আলাদাভাবে যাচাই করা।

## ১. সেবাগুলো কী করে?

**FTP** server ও client-এর মধ্যে file upload/download করে। FTP control connection সাধারণত TCP 21 ব্যবহার করে; data connection-এর port active/passive mode অনুযায়ী ভিন্ন হতে পারে। সাধারণ FTP username, password ও data encryption ছাড়া পাঠাতে পারে: বাস্তবে সংবেদনশীল তথ্যের জন্য অনুমোদিত secure বিকল্প ব্যবহার করুন।

**SMTP** mail পাঠাতে ব্যবহৃত হয়; এই simulator lab-এ client থেকে server-এ পাঠানো দেখব। **POP3** client-কে mailbox থেকে mail গ্রহণ করতে দেয়। Plain SMTP/POP3-এর পরিচিত port যথাক্রমে TCP 25 ও 110; বাস্তব deployment-এ submission, TLS এবং authentication-এর জন্য অন্য port ও সেটিং থাকতে পারে।

একটি **network printer**-এর নিজস্ব network interface ও IP থাকতে পারে। স্থিরভাবে খুঁজে পেতে static IP অথবা উপযুক্ত DHCP reservation ব্যবহার করা যায়। কেবল ping সফল হওয়া মানে বাস্তব print job, driver বা permission সফল—এমন নয়।

## ২. সমন্বিত lab topology

একটি router, দুটি switch, দুটি PC, একটি server ও একটি Printer-PT ব্যবহার করুন। Copper straight-through cable দিয়ে device যুক্ত করুন। দুটি subnet পৃথক Layer 2 segment-এ রাখুন। Simulator model অনুযায়ী interface নাম ও GUI পরিবর্তিত হতে পারে।

```text
PC0 .21 (DHCP) -- SW1 -- R1 G0/0 .1
PC1 .22 (DHCP) --/       R1 G0/1 .1 -- SW2 -- Server .10 (FTP + email)
                              192.168.20.0/24  `-- Printer .20
         192.168.10.0/24
```

| Device | Address / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| R1 G0/1 | `192.168.20.1 / 255.255.255.0` | — |
| PC0, PC1 | DHCP; `.21` বা পরের available address | `192.168.10.1` |
| Server | `192.168.20.10 / 255.255.255.0` | `192.168.20.1` |
| Printer | `192.168.20.20 / 255.255.255.0` | `192.168.20.1` |

PC address `.21`/`.22` কোন ক্রমে বরাদ্দ হবে তা নিশ্চিত নয়। এই lab-এ server LAN-এর address DHCP দিয়ে দেওয়া হচ্ছে না; সেখানে ভবিষ্যতে DHCP pool যোগ করলে static server ও printer address বাদ রাখুন অথবা reservation পরিকল্পনা করুন।

## ৩. Router ও end-device configuration

Router CLI-তে initial dialog এলে `no` দিন। Interface নাম model অনুযায়ী মিলিয়ে user EXEC থেকে চালান:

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
ip dhcp excluded-address 192.168.10.1 192.168.10.20
ip dhcp pool CLIENTS
network 192.168.10.0 255.255.255.0
default-router 192.168.10.1
end
copy running-config startup-config
```

PC দুটিতে **Desktop → IP Configuration → DHCP** বাছুন। Server-এর একই screen-এ table অনুযায়ী static IP, mask ও gateway দিন। Printer-PT-তে **Config → Settings**-এ gateway এবং **Config → FastEthernet0**-তে IP ও mask দিন; port চালু আছে কি না দেখুন। এই GUI-র নাম version অনুযায়ী আলাদা হতে পারে।

Router-এর privileged EXEC-এ `show ip interface brief`, `show ip route` ও `show ip dhcp binding` চালান। দুই interface `up/up`, দুই subnet connected এবং PC lease দেখা প্রত্যাশিত। PC থেকে প্রথমে `ping 192.168.20.10` ও `ping 192.168.20.20` পরীক্ষা করুন; প্রথম packet ARP-এর জন্য timeout হতে পারে। Ping ব্যর্থ হলে service setup-এর আগে link, IP, mask ও উভয় LAN-এর gateway ঠিক করুন।

## ৪. FTP upload ও download

1. Server → **Services → FTP** On করুন। একটি test user, যেমন `labuser`, তৈরি করুন; শুধুমাত্র প্রয়োজনীয় read, write ও list permission দিন। Password শুধু lab-এর জন্য বেছে নিন; বাস্তব credential ব্যবহার করবেন না।
2. PC0 → **Desktop → Text Editor**-এ `notes.txt` নামে একটি test file save করুন। PC0-এর command prompt-এ `dir` দিয়ে local file আছে কি না দেখুন।
3. PC0-এর command prompt-এ `ftp 192.168.20.10` চালিয়ে GUI-তে তৈরি username/password দিন। `ftp>` prompt-এ `put notes.txt`, তারপর `dir` ও `quit` চালান। সফল transfer message ও server file list পরীক্ষা করুন।
4. PC1 থেকে একইভাবে login করে `dir`, `get notes.txt`, `quit` চালান; PC1 command prompt-এ `dir` দিয়ে local copy দেখুন। FTP prompt-এর command ও PC command prompt-এর command আলাদা।

```text
PC0 -- put notes.txt --> FTP server -- get notes.txt --> PC1
```

Login ব্যর্থ হলে FTP service, username/password ও permission দেখুন। Transfer ব্যর্থ হলে filename ও client file, server-এ স্থান/permission এবং version-এর command support যাচাই করুন। Ping সফল হলেও FTP service বা login ব্যর্থ হতে পারে।

## ৫. Email send ও receive

1. একই server → **Services → EMAIL**-এ SMTP ও POP3 On করুন। Domain `office.example.test` লিখে **Set** করুন। `user0` ও `user1` নামে দুটি test account ও lab-only password যোগ করুন।
2. PC0 ও PC1 → **Desktop → Email**-এ যথাক্রমে `user0@office.example.test`, `user1@office.example.test` দিন। দুই client-এ incoming ও outgoing server `192.168.20.10` দিন; username ও password সংশ্লিষ্ট account-এর হতে হবে। IP সরাসরি ব্যবহার করায় এখানে DNS record প্রয়োজন নেই।
3. PC0 থেকে PC1-এ একটি test mail compose ও send করুন। PC1-এ **Receive** করে message পড়ুন। উল্টো দিকেও পরীক্ষা করুন।

```text
PC0 -- SMTP --> server mailbox -- POP3 --> PC1
```

Address/domain, server IP, user/password, SMTP/POP3 service ও routing পরীক্ষা করুন। Simulator-এর send/receive ফলই যাচাই করুন; এটি বাস্তব internet mail delivery বা নিরাপত্তার প্রমাণ নয়।

## ৬. Shared printer যাচাই

PC0 ও PC1 থেকে `ping 192.168.20.20` চালান এবং প্রয়োজনে Simulation mode-এ **Add Simple PDU** দিয়ে পরীক্ষা করুন। Printer IP, mask, gateway, port status ও অন্য device-এর সঙ্গে IP conflict আছে কি না দেখুন। এই পরীক্ষা network reachability দেখায়; Packet Tracer-এ পূর্ণ print queue বা driver behavior সবসময় simulate নাও হতে পারে। বাস্তব printer-এ উপযুক্ত driver, protocol ও permission দিয়ে একটি test page আলাদাভাবে পরীক্ষা করতে হবে।

## অতিরিক্ত lab ১: FTP-র পৃথক server subnet

এটি উপরের integrated lab থেকে **আলাদা project** এবং [মূল FTP scenario](../../Extras/ftp-server-lab.md)-এর address plan ব্যবহার করে। R1 G0/0 → SW1 → PC0–PC3; R1 G0/1 → FTP Server সংযোগ দিন। Server-এর gateway ছাড়া remote PC-তে reply ফেরার পথ থাকবে না।

| Device | Address / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.1.1 / 255.255.255.0` | — |
| R1 G0/1 | `10.10.10.1 / 255.255.255.0` | — |
| FTP Server | `10.10.10.2 / 255.255.255.0` | `10.10.10.1` |
| PC0, PC1, PC2, PC3 | যথাক্রমে `192.168.1.2`, `.3`, `.4`, `.5` /24 | `192.168.1.1` |

**R1 CLI**-তে, নিজের isolated lab-এ:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.1.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 10.10.10.1 255.255.255.0
 no shutdown
 exit
end
copy running-config startup-config
show ip interface brief
show ip route
```

Save prompt-এ default filename গ্রহণ করুন। দুই subnet directly connected; এই এক-router topology-তে static route লাগে না। Server ও PC-তে **Desktop → IP Configuration → Static** দিয়ে table-এর মান দিন। Server → **Services → FTP → On**, নিজের lab-only user/password ও প্রয়োজনীয় list/read/write permission দিন; delete/rename পরীক্ষা না করলে সেগুলো প্রয়োজন নেই।

PC0-তে Text Editor দিয়ে `notes.txt` save করুন; Command Prompt-এ `dir`, `ping 192.168.1.1`, `ping 10.10.10.2`। তারপর `ftp 10.10.10.2` দিয়ে login; `ftp>` prompt-এ `dir`, `put notes.txt`, `dir`, `quit` চালান। PC1 থেকে login করে `get notes.txt`, `quit`, তারপর PC1-এর command prompt-এ `dir` দিয়ে local file দেখুন। Server file list এবং transfer message-ও পরীক্ষা করুন। নামের space simulator-এ সমস্যা করতে পারে, তাই সরল filename ব্যবহার করুন। Ping সফল হওয়া FTP login বা transfer-এর প্রমাণ নয়। FTP encrypted নয়; real credentials ব্যবহার করবেন না।

## অতিরিক্ত lab ২: দুই subnet-এ email send ও receive

এটি আরেকটি **স্বতন্ত্র project**, [মূল email scenario](../../Extras/email-server-lab.md)-এর plan অনুসারে। R1 G0/0 → SW1 → PC0; R1 G0/1 → SW2 → PC1 ও Email Server। আগের FTP router-এর address plan এখানে একসঙ্গে ব্যবহার করবেন না।

| Device | Static address / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| R1 G0/1 | `192.168.20.1 / 255.255.255.0` | — |
| PC0 | `192.168.10.3 / 255.255.255.0` | `192.168.10.1` |
| PC1 | `192.168.20.2 / 255.255.255.0` | `192.168.20.1` |
| Email Server | `192.168.20.3 / 255.255.255.0` | `192.168.20.1` |

R1-এ উপরের integrated lab-এর দুই interface configuration ব্যবহার করুন: G0/0 `192.168.10.1/24`, G0/1 `192.168.20.1/24`, উভয়ে `no shutdown`। এই variant-এ PC-তে DHCP নয়, table অনুযায়ী static দিন। `show ip interface brief` ও `show ip route`-এ interfaces ও connected subnet যাচাই করুন।

Server → **Services → EMAIL**: SMTP ও POP3 On, domain `university.com` লিখে **Set**, `pc0` ও `pc1` নামে দুই lab-only account তৈরি করুন। নামটি simulator test-এর জন্য, বাস্তব domain বা mail delivery দাবি নয়। PC0 → **Desktop → Email**-এ address `pc0@university.com`, username `pc0`, incoming/outgoing server `192.168.20.3` ও সংশ্লিষ্ট নিজের lab password দিন; PC1-এ `pc1@university.com`, username `pc1` ও একই server দিন। IP সরাসরি ব্যবহারে DNS record প্রয়োজন নেই।

PC0 থেকে PC1-কে mail **Send** করুন; PC1-এ **Receive** করে inbox-এ subject/body দেখুন। উল্টো দিকেও পরীক্ষা করুন। প্রথমে `ping 192.168.20.3` দিয়ে reachability দেখুন, তারপর SMTP ও POP3 service, domain Set, account, client password এবং server gateway পরীক্ষা করুন। Send button চাপা বা server ping সফল হওয়া recipient inbox-এ delivery-এর প্রমাণ নয়। SMTP/POP3 lab transport encrypted ধরে নেবেন না।

উভয় lab-এর GUI ও command simulator version অনুযায়ী ভিন্ন হতে পারে; Packet Tracer-এ এখানে কোনো ফল চালিয়ে নিশ্চিত করা হয়নি।

## অতিরিক্ত lab: DHCP office ও static network printer

এটি আগের integrated topology থেকে **আলাদা project**, [মূল printer scenario](../../Extras/office-shared-printer-lab.md)-এর address plan ব্যবহার করে। একটি 1941 router, 2960 switch, তিনটি PC ও Printer-PT নিন; সব device switch-এ সংযুক্ত করুন। R1 G0/0 `192.168.1.1/24`, printer `192.168.1.10/24` gateway `192.168.1.1`; PC0–PC2 DHCP।

**R1 CLI:**

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.1.1 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.1.1 192.168.1.10
ip dhcp pool OFFICE_LAN
 network 192.168.1.0 255.255.255.0
 default-router 192.168.1.1
 exit
end
copy running-config startup-config
show ip interface brief
show ip dhcp binding
```

Save prompt-এ default filename গ্রহণ করুন। Printer → **Config → Settings**-এ gateway `192.168.1.1`, **Config → FastEthernet0**-এ port On ও static IP `192.168.1.10`, mask `255.255.255.0` দিন। তিন PC-তে **Desktop → IP Configuration → DHCP**; `.11` বা পরে উপলব্ধ address প্রত্যাশিত, নির্দিষ্ট PC-র lease number নিশ্চিত নয়। Exclusion static printer address dynamic allocation থেকে বাদ রাখে; existing duplicate lease থাকলে আলাদাভাবে সমাধান করুন।

প্রতিটি PC-তে `ipconfig`, `ping 192.168.1.10` ও `arp -a` চালান; প্রথম ping ARP-এ timeout হলে পুনরায় চেষ্টা করুন। Packet Tracer-এ **Add Simple PDU** দিয়ে PC → printer ICMP test-ও করতে পারেন। Port status/cable, subnet mask, duplicate IP ও lease binding মিলিয়ে দেখুন। একই subnet-এ direct communication-এর জন্য gateway লাগে না, তবে অন্য subnet থেকে reply পাঠাতে printer-এর উপযুক্ত gateway দরকার। Static IP ছাড়াও সঠিক DHCP reservation ব্যবহার করা যায়। Ping/PDU শুধু reachability—বাস্তব print queue, driver, permissions বা successful print job প্রমাণ নয়। Packet Tracer-এ এখানে এই নতুন run করা হয়নি।

## ৭. কুইজ

<details><summary>১. FTP-তে `put` ও `get` কী করে?</summary>

`put` client থেকে upload করে; `get` server থেকে download করে।
</details>
<details><summary>২. সাধারণ FTP কি নিরাপদে password encrypt করে?</summary>

না; সাধারণ FTP-কে encrypted ধরে নেওয়া যাবে না।
</details>
<details><summary>৩. এই lab-এ SMTP ও POP3-এর ভূমিকা কী?</summary>

SMTP mail পাঠায়; POP3 mailbox থেকে গ্রহণে ব্যবহৃত হয়।
</details>
<details><summary>৪. Printer IP স্থির রাখতে দুটি উপায় কী?</summary>

Static IP অথবা উপযুক্ত DHCP reservation।
</details>
<details><summary>৫. Printer ping সফল হলেই কি print job সফল?</summary>

না; driver, service, permission ও বাস্তব print test আলাদা যাচাই।
</details>

[← আগের অধ্যায়](10-dns-http-server.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](../04-switching-l2-security/12-vlan-fundamentals.md)
