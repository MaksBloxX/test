Language: **বাংলা (Default)** | [Switch to English](../../en/course/01-foundations/02-osi-tcp-ip.md)

# ০২. OSI, TCP/IP ও ডেটার যাত্রা

**মডিউল:** ০১ — Networking Foundations  
**সময়:** প্রায় ৯০ মিনিট  
**পূর্বশর্ত:** [০১. নেটওয়ার্কের ভিত্তি ও টপোলজি](01-network-basics-topologies.md)  
**ল্যাব:** Packet Tracer-এ নিজে তৈরি করুন; এই অধ্যায়ের জন্য আলাদা `.pkt` দেওয়া নেই।

## শেখার লক্ষ্য

- OSI-এর সাতটি layer ও TCP/IP model-এর সম্পর্ক ব্যাখ্যা করা।
- Data encapsulation, PDU ও প্রতিটি hop-এ frame-এর পরিবর্তন বুঝতে পারা।
- DNS, ARP, IP, TCP/UDP ও HTTP ব্যবহার করে একটি request-এর পথ বর্ণনা করা।
- Packet Tracer Simulation mode এবং মৌলিক `show` ও `ping` দিয়ে যোগাযোগ যাচাই করা।

## ১. Layer দিয়ে কেন বুঝি?

নেটওয়ার্কে application, ঠিকানা নির্ধারণ ও বৈদ্যুতিক বা বেতার সংকেতের মতো অনেক কাজ একসঙ্গে হয়। Layer model এগুলোকে ভাগ করে আলোচনা ও troubleshooting সহজ করে। **OSI** একটি ধারণাগত সাত-layer reference model; **TCP/IP** internet protocol suite ও তার প্রচলিত স্তরায়ন বোঝায়। বাস্তবে সব protocol একটি layer-এর সীমানায় নিখুঁতভাবে আটকে থাকে না।

| OSI | কাজ ও উদাহরণ | TCP/IP-এর প্রচলিত চার স্তর |
| --- | --- | --- |
| ৭ Application | Application-এর network service; HTTP, DNS | Application |
| ৬ Presentation | Data representation, encoding, compression ও encryption-এর ধারণা | Application |
| ৫ Session | যোগাযোগের session পরিচালনার ধারণা | Application |
| ৪ Transport | Process-to-process delivery, TCP/UDP port | Transport |
| ৩ Network | IP addressing ও packet routing | Internet |
| ২ Data Link | স্থানীয় link-এ frame, MAC ও error detection | Network access |
| ১ Physical | মাধ্যমের ওপর bit বহনকারী signal | Network access |

Layer 5–7-এর সীমা বাস্তব implementation-এ প্রায়ই মিশে যায়। উদাহরণস্বরূপ TLS-কে শেখার সুবিধায় presentation-এর সঙ্গে আলোচনা করা যায়, কিন্তু একে সব ক্ষেত্রে OSI layer 6-এ সীমাবদ্ধ ভাবা ঠিক নয়।

## ২. Encapsulation ও PDU

পাঠানোর সময় protocol তথ্য বা header যোগ করে; প্রাপক পর্যায়ক্রমে সেগুলো পরীক্ষা ও অপসারণ করে। একটি layer-এর আদান-প্রদানের একককে **PDU** (protocol data unit) বলা হয়।

```text
Application      data
Transport        [ TCP/UDP header | data ]               segment / datagram
Network          [ IP header | transport PDU ]           packet
Data Link        [ Ethernet header | IP packet | FCS ]   frame
Physical         010101...                               bits / signals
```

চিত্রটি সরলীকৃত: protocol ও মাধ্যম অনুযায়ী অতিরিক্ত header, trailer বা segmentation থাকতে পারে। Ethernet FCS frame-এ ত্রুটি শনাক্ত করতে সাহায্য করে; একা এটি হারানো data পুনরুদ্ধার করে না। Ethernet hop থেকে অন্য link-এ পাঠানোর সময় router পুরোনো frame সরিয়ে নতুন link-এর জন্য নতুন frame তৈরি করে। IP packet সাধারণত শেষ গন্তব্যের উদ্দেশ্যে থাকে, যদিও TTL কমে এবং NAT-এর মতো ব্যবস্থা IP address বদলাতে পারে।

## ৩. এক নজরে প্রতিটি layer

**Physical:** Copper-এ বৈদ্যুতিক, fibre-এ আলোক এবং wireless-এ radio signal ব্যবহার হয়। Bit-কে সরলভাবে সবসময় “১ = high voltage” ভাববেন না; encoding ও modulation প্রযুক্তিভেদে আলাদা। Bit rate ও symbol rate-ও এক নয়। Cable, connector, distance, interference ও speed/duplex mismatch সমস্যা তৈরি করতে পারে। Link light জ্বললেও IP বা application যে ঠিক আছে তার প্রমাণ নয়।

**Data Link:** Ethernet frame-এ source ও destination MAC থাকে। Switch source MAC ও ingress port শিখে forwarding করে; VLAN একই switch-এ আলাদা Layer 2 domain তৈরি করতে পারে। IPv4-এ ARP local next-hop IP-এর MAC খুঁজে পায়। একই subnet হলে destination host-এর MAC, আর remote subnet হলে সাধারণত gateway-এর MAC লাগে। IPv6-এ ARP নয়, Neighbor Discovery ব্যবহৃত হয়।

**Network:** IP address ও prefix দিয়ে network চিহ্নিত হয়। Router destination IP এবং routing table অনুযায়ী next hop বেছে নেয়। Default gateway হলো অন্য network-এ যাওয়ার জন্য host-এর পরবর্তী পথ; gateway নিজে destination server নয়। NAT থাকলে address translation হতে পারে।

**Transport:** Port নম্বর দিয়ে host-এর application process আলাদা করা হয়। TCP connection-oriented এবং sequencing, acknowledgment, retransmission ও flow control ব্যবহার করে; congestion control network load সামলাতে সাহায্য করে। UDP connectionless এবং নিজে TCP-এর মতো reliability দেয় না। TCP তিন ধাপে connection শুরু করে: SYN → SYN-ACK → ACK। MTU link-এ packet আকারের সীমা; MSS TCP segment-এর data অংশের সীমার সঙ্গে সম্পর্কিত।

**Session, Presentation ও Application:** Session কথোপকথনের ধারাবাহিকতা নিয়ে আলোচনা করে; TCP connection, application login session এবং browser cookie এক জিনিস নয়। Presentation আলোচনায় UTF-8 encoding, compression ও encryption আসে। HTTPS-এ TLS data সুরক্ষিত করে, কিন্তু সব metadata গোপন করে না। Application layer-এ HTTP request/response বা DNS query-এর মতো কাজ হয়।

## ৪. Browser থেকে server: একটি উদাহরণ

```text
Browser -> DNS resolver -> destination IP
        -> local next-hop MAC (ARP, যদি প্রয়োজন হয়)
        -> switch -> gateway/router -> network -> server
        <- response, return path ও local link-এ নতুন frame
```

1. Browser একটি domain-এর IP জানতে cache বা DNS ব্যবহার করতে পারে। DNS সাধারণত UDP/53 ব্যবহার করে, তবে TCP/53-ও ব্যবহার করতে পারে। Cached answer বা বিদ্যমান connection থাকলে সব ধাপ প্রতিবার হবে না।
2. Destination remote হলে host subnet mask দিয়ে তা বুঝে default gateway বেছে নেয়। IPv4 ARP-এ gateway-এর local MAC জানতে পারে।
3. HTTPS-এর সাধারণ TCP উদাহরণে TCP connection এবং TLS negotiation-এর পর HTTP request পাঠানো হয়। তবে HTTP/3 **QUIC over UDP** ব্যবহার করে; সেটিকে TCP handshake ধরে বর্ণনা করবেন না।
4. প্রতিটি router destination IP দেখে packet forward করে এবং পরবর্তী link-এর জন্য নতুন frame তৈরি করে। Server response দিলে ফেরার route থাকতে হবে। Browser HTML-এর পাশাপাশি CSS, script বা image-এর জন্য আরও request করতে পারে।

## ৫. Packet Tracer lab: request অনুসরণ

**Topology:** একটি PC, একটি 2960 switch এবং একটি Server; একই local network। DNS ও HTTP server একই device-এ চালু হবে। বাস্তব internet বা TLS behavior এখানে ধরে নেওয়া হচ্ছে না।

```text
PC0 Fa0 ---- Fa0/1 SW1 Fa0/2 ---- Fa0 Server0
192.168.10.10/24                  192.168.10.20/24
```

1. Copper straight-through cable দিয়ে device যুক্ত করুন। PC0-তে **Desktop → IP Configuration**-এ IP `192.168.10.10`, mask `255.255.255.0`, DNS `192.168.10.20` দিন। Server0-তে IP `192.168.10.20` ও একই mask দিন। এই local-only lab-এ gateway প্রয়োজন নেই।
2. Server0-এর **Services → DNS** চালু করে `lab.example.test` নামের A record হিসেবে `192.168.10.20` যোগ করুন। **Services → HTTP** চালু আছে কি না দেখুন।
3. PC0 command prompt-এ `ipconfig` ও `ping 192.168.10.20` চালান; তারপর PC0-এর web browser-এ `http://lab.example.test` খুলুন। এটি HTTP, HTTPS নয়।
4. Simulation mode-এ DNS, ARP, TCP ও HTTP filter করে নতুন request চালান; **Capture/Forward** দিয়ে event পরীক্ষা করুন। Cache বা আগের connection-এর কারণে সব event না এলে scenario reset বা cache clear করে আবার চেষ্টা করুন।
5. Switch CLI-তে নিচের verification command চালান:

```text
Switch> enable
Switch# show interfaces status
Switch# show mac address-table dynamic
```

Connected port ও dynamic MAC entry দেখুন। PC-তে `ipconfig`-এ address/mask/DNS, ping-এ reply এবং browser-এ server page পাওয়া প্রত্যাশিত; প্রথম ping ARP-এর জন্য আংশিক timeout হতে পারে। Output ও simulation support Packet Tracer version অনুযায়ী ভিন্ন হতে পারে।

### সমস্যা হলে

- **Link down:** সঠিক cable, port ও device status দেখুন; link up হওয়ার সময় দিন।
- **IP-তে ping চলে না:** দুই host-এর address ও mask, switch port এবং VLAN যাচাই করুন।
- **IP-তে কাজ করে, নাম চলে না:** PC-এর DNS address, server-এর DNS service ও A record যাচাই করুন।
- **নাম resolve হয়, page আসে না:** server-এর HTTP service, IP reachability এবং browser URL দেখুন। একই subnet-এর এই lab-এ router বা gateway দিয়ে সমস্যা সমাধানের চেষ্টা করবেন না।

## অতিরিক্ত lab: একই browser সমস্যায় layer ধরে diagnosis

উপরের PC–switch–Server0 topology সচল করে আলাদা `.pkt` copy save করুন। প্রথমে PC0 থেকে server IP ping, `http://192.168.10.20` এবং `http://lab.example.test`-এর প্রকৃত baseline রেকর্ড করুন। দুইটি fault **একবারে একটি করে** শুধু বিচ্ছিন্ন lab-এ দিন এবং প্রতিবার restore করুন।

| Fault | পরীক্ষা | সম্ভাব্য ব্যাখ্যা |
| --- | --- | --- |
| PC0-তে DNS server IP সাময়িক ভুল বা খালি | IP URL ও name URL আলাদাভাবে খুলুন; client DNS ও Server0 A record দেখুন | IP URL চললেও name fail হলে DNS path/configuration আলাদা করে যাচাই করুন। |
| DNS ঠিক রেখে Server0 → Services → HTTP Off | IP ও name URL আবার পরীক্ষা করুন; DNS service/A record এবং HTTP toggle দেখুন | Name resolution থাকলেও application service বন্ধ থাকতে পারে। |

প্রথম fault-এর পরে PC DNS `192.168.10.20` ফিরিয়ে name URL retest; দ্বিতীয় fault-এর পরে HTTP On করে দুই URL retest করুন। Cache বা পুরোনো browser connection ফল প্রভাবিত করতে পারে; নতুন request এবং Simulation mode-এ DNS/TCP/HTTP event দেখুন। Ping ব্যর্থ হলেই HTTP অবশ্যই ব্যর্থ—এমন নয়, কারণ ICMP filter হতে পারে। কোনো এক layer-এর উপসর্গ একা root cause প্রমাণ নয়; source, পরিবর্তন, expected বনাম actual ও recovery লিখুন। Packet Tracer এখানে চালানো হয়নি।

## ৬. নিজেকে যাচাই করুন

<details><summary>১. OSI ও TCP/IP কি একই সংখ্যক layer ব্যবহার করে?</summary>

না। OSI-তে সাতটি; প্রচলিত TCP/IP বর্ণনায় চারটি layer ব্যবহৃত হয়।
</details>

<details><summary>২. অন্য subnet-এর server-এ পাঠানোর Ethernet frame-এ destination MAC কার?</summary>

প্রথম স্থানীয় hop-এ সাধারণত default gateway-এর MAC; গন্তব্য IP server-এর থাকে।
</details>

<details><summary>৩. DNS কি কেবল UDP ব্যবহার করে?</summary>

না। সাধারণত UDP/53 ব্যবহার হলেও DNS TCP/53-ও ব্যবহার করতে পারে।
</details>

<details><summary>৪. Link light জ্বললে HTTP সেবা অবশ্যই চলবে কি?</summary>

না। এটি physical/link status-এর ইঙ্গিত মাত্র; IP, DNS ও service আলাদাভাবে পরীক্ষা করতে হয়।
</details>

<details><summary>৫. প্রতিটি HTTPS request কি সবসময় নতুন TCP handshake শুরু করে?</summary>

না। বিদ্যমান connection পুনর্ব্যবহার হতে পারে; HTTP/3 আবার QUIC over UDP ব্যবহার করে।
</details>

[← আগের অধ্যায়](01-network-basics-topologies.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](03-mac-ethernet-arp.md)
