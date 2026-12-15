Language: **বাংলা (Default)** | [Switch to English](../../en/course/03-cli-core-services/11-ftp-email-shared-printer.md)

# ১১. FTP, Email ও Shared Printer

**মডিউল:** ০৩ — Cisco CLI ও Core Services  
**সময়:** প্রায় ১২০ মিনিট  
**পূর্বশর্ত:** [DNS ও HTTP Server](10-dns-http-server.md)  
**ল্যাব ফাইল:** [FTP](../../pkt-files/practice/FTP-Server.pkt) · [Email](../../pkt-files/practice/Email-Server.pkt) · [Printer](../../pkt-files/practice/office-shared-printer-network.pkt)। নিচের সমন্বিত lab চাইলে নিজে তৈরি করুন; প্রস্তুত ফাইলের address plan আলাদা হতে পারে।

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
