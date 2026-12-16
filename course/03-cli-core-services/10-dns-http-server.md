Language: **বাংলা (Default)** | [Switch to English](../../en/course/03-cli-core-services/10-dns-http-server.md)

# ১০. DNS ও HTTP Server

**মডিউল:** ০৩ — Cisco CLI ও Core Services  
**সময়:** প্রায় ৯০ মিনিট  
**পূর্বশর্ত:** [DHCP ও DORA](09-dhcp-dora.md)  
**ল্যাব ফাইল:** [DNS ও HTTP `.pkt`](../../labs/pkt/labs/lesson-04-dns-http-server.pkt); নিচের topology চাইলে নিজে তৈরি করুন।

## শেখার লক্ষ্য

- DHCP, DNS ও HTTP-এর ভিন্ন কাজ ব্যাখ্যা করা।
- Packet Tracer-এ DNS A record ও HTTP service configure করা।
- IP এবং domain name দিয়ে service যাচাই করা।
- একাধিক server-এর record ও page পরীক্ষা করা।
- Name resolution ও web service সমস্যার পার্থক্য খুঁজে বের করা।

## ১. DHCP, DNS ও HTTP একসঙ্গে

**DHCP** client-কে IP configuration দেয়; **DNS** নামের জন্য IP address খুঁজতে সাহায্য করে; **HTTP** client ও web server-এর মধ্যে request ও response বহন করে। DHCP থেকে DNS server-এর address পাওয়া মানেই DNS record বা web service নিজে তৈরি হয়েছে—এমন নয়।

```text
PC -- DHCP --> IP, mask, gateway, DNS address
PC -- DNS  --> lab.example.test = 192.168.10.10
PC -- HTTP --> 192.168.10.10 --> web page
```

DNS সাধারণত UDP port 53, প্রয়োজনে TCP port 53-ও ব্যবহার করে। HTTP সাধারণত TCP port 80 ব্যবহার করে। HTTPS সাধারণত port 443-এ TLS ব্যবহার করে; এই lab HTTP, তাই encrypted HTTPS ধরে নেবেন না। Cache বা বিদ্যমান connection থাকলে প্রতিবার সব packet দেখা নাও যেতে পারে।

## ২. Topology ও পরিকল্পনা

একটি router, একটি 2960 switch, দুটি PC ও দুটি Packet Tracer server নিন। Router G0/0 ও সব end device switch-এ copper straight-through cable দিয়ে যুক্ত করুন। এই topology-তে দুটি server একই subnet-এ; router DHCP ও gateway দেবে।

```text
                   R1 G0/0 .1 (DHCP)
                             |
                            SW1
               +-------------+-------------+
            PC0, PC1      Server0 .10   Server1 .11
             DHCP         DNS + HTTP       HTTP
```

সব address `192.168.10.0/24`-এ। Router G0/0 `192.168.10.1`; Server0 `192.168.10.10`; Server1 `192.168.10.11`; mask `255.255.255.0` এবং server gateway `192.168.10.1`। PC DHCP পাবে। Server-এর DNS setting দরকার হলে `192.168.10.10` দিন।

| DNS record | Address | উদ্দেশ্য |
| --- | --- | --- |
| `lab.example.test` | `192.168.10.10` | Server0-এর page |
| `office.example.test` | `192.168.10.11` | Server1-এর page |

`.test` নামগুলো শুধু উদাহরণ; public DNS-এ এগুলো থাকার দাবি নয়।

## ৩. Router ও DHCP configure করুন

Router CLI-তে initial dialog এলে `no` দিন। Interface নাম আপনার model অনুসারে মিলিয়ে নিচের command চালান:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
no shutdown
exit
ip dhcp excluded-address 192.168.10.1 192.168.10.20
ip dhcp pool OFFICE
network 192.168.10.0 255.255.255.0
default-router 192.168.10.1
dns-server 192.168.10.10
end
copy running-config startup-config
```

Exclusion gateway ও static server-এর address DHCP থেকে বাদ রাখে। Excluded address server-এ নিজে বসিয়ে দিতে হবে। Save করার filename prompt এলে ডিফল্ট গ্রহণ করুন।

## ৪. DNS ও web server configure করুন

1. Server0 → **Desktop → IP Configuration**-এ static IP `192.168.10.10`, mask `255.255.255.0`, gateway `192.168.10.1` দিন। Server1-এ একইভাবে IP `192.168.10.11` দিন।
2. Server0 → **Services → DNS**-এ service **On** করুন; table-এর দুটি নামের জন্য উপযুক্ত A record যোগ করুন। DNS record Server0-তে থাকলেও দ্বিতীয় page Server1-এ থাকবে।
3. উভয় server-এ **Services → HTTP** **On** করুন। প্রতিটির `index.html`-এ ভিন্ন text দিন এবং save করুন, যাতে কোন server সাড়া দিয়েছে বোঝা যায়। Simulator-এর GUI version অনুযায়ী control-এর নাম ভিন্ন হতে পারে।
4. PC0 ও PC1 → **Desktop → IP Configuration → DHCP** বেছে নিন। Client-এ প্রাপ্ত IP, mask, gateway এবং DNS `192.168.10.10` যাচাই করুন।

একই IP-তে একাধিক নামের DNS record যোগ করা যায়; কিন্তু record যোগ করলেই আলাদা website বা virtual hosting configure হয়ে যায় না। Packet Tracer HTTP service-এর ক্ষমতা version অনুযায়ী যাচাই করুন।

## ৫. যাচাই ও packet flow

Router-এর privileged EXEC-এ:

```text
show ip interface brief
show ip dhcp pool
show ip dhcp binding
```

G0/0 `up/up` ও দুই PC-এর DHCP binding প্রত্যাশিত। PC0-এর command prompt-এ:

```text
ipconfig /all
ping 192.168.10.10
ping 192.168.10.11
```

`ipconfig /all` সমর্থিত না হলে `ipconfig` ব্যবহার করুন; প্রথম ping packet ARP-এর জন্য timeout হতে পারে। PC browser-এ প্রথমে `http://192.168.10.10`, এরপর `http://lab.example.test` ও `http://office.example.test` খুলুন। Server0 ও Server1-এর আলাদা page প্রত্যাশিত। PC1 থেকেও পরীক্ষা করুন।

Simulation mode-এ DHCP, DNS, ARP, TCP ও HTTP filter দিয়ে **Capture/Forward** করুন: DHCP configuration → DNS query/response → server-এর IP-তে HTTP request/response দেখুন। Cached DNS বা বিদ্যমান connection থাকলে সব ধাপ পুনরায় দেখা নাও যেতে পারে। Simulator support ও output version অনুযায়ী আলাদা হতে পারে।

## ৬. সমস্যা সমাধান

- **DHCP address নেই:** link, router interface `no shutdown`, pool network ও binding পরীক্ষা করুন।
- **Server IP-তে ping নেই:** static IP/mask, cable ও switch port দেখুন। একই subnet-এর পরীক্ষায় gateway failure-কে local ping failure-এর কারণ ধরে নেবেন না।
- **IP দিয়ে page আসে, নাম দিয়ে আসে না:** PC-এর DNS address, Server0-এর DNS service ও A record-এর নাম/ঠিকানা যাচাই করুন। বানান ভুলে “Host Name Unresolved” হতে পারে।
- **নাম resolve হয় কিন্তু page আসে না:** record-এর destination IP, সংশ্লিষ্ট server-এর HTTP service এবং `index.html` পরীক্ষা করুন। DNS server ও web server একই device হওয়া বাধ্যতামূলক নয়।
- **IP conflict:** DHCP exclusion ও দুটি server-এর static address আলাদা কি না দেখুন।

## Multiple website lab: দুই server ও DNS troubleshooting

এটি আগের lab-এর **বিকল্প address plan**; নতুন বিচ্ছিন্ন Packet Tracer project ব্যবহার করুন। মূল [DNS/HTTP lab](../../lessons/04-dns-http-server.md)-এর দুই-server scenario এখানে পুনর্গঠিত। নিচের নামগুলো শুধু simulator-এর local DNS test; বাস্তব domain-এর মালিকানা বা Internet service বোঝায় না।

```text
PC0/PC1 -- SW1 -- R1 G0/0 (DHCP + gateway 192.168.1.1)
             |-- Server0 192.168.1.100 (DNS + office HTTP)
             `-- Server1 192.168.1.99  (coffee HTTP)
```

| Device | IP / mask | Gateway | DNS |
| --- | --- | --- | --- |
| R1 G0/0 | `192.168.1.1 / 255.255.255.0` | — | — |
| Server0 | `192.168.1.100 / 255.255.255.0` static | `192.168.1.1` | `192.168.1.100` |
| Server1 | `192.168.1.99 / 255.255.255.0` static | `192.168.1.1` | `192.168.1.100` |
| PC0 ও PC1 | DHCP | `192.168.1.1` | `192.168.1.100` |

একটি switch-এ R1, দুই PC ও দুই server সংযুক্ত করুন; model অনুযায়ী cable/port মিলান। নিচের **R1 CLI** একটি নতুন lab-এর জন্য, আগের address plan-এর ওপর অন্ধভাবে চালাবেন না:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.1.1 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.1.1 192.168.1.10
ip dhcp excluded-address 192.168.1.99 192.168.1.100
ip dhcp pool OFFICE
 network 192.168.1.0 255.255.255.0
 default-router 192.168.1.1
 dns-server 192.168.1.100
 exit
end
copy running-config startup-config
show ip interface brief
show ip dhcp binding
show ip dhcp pool
```

Save prompt-এ default filename গ্রহণ করুন। Exclusion static gateway ও server IP dynamic lease থেকে সরিয়ে রাখে; অন্য static IP থাকলে সেগুলোও plan করুন। দুই Server-এর **Desktop → IP Configuration**-এ table-এর মান দিন। Server0-তে **Services → DNS → On** করে নিচের A record যোগ করুন। Server0 ও Server1-এ আলাদাভাবে **Services → HTTP → On** করে প্রত্যেক `index.html`-এ আলাদা lab heading দিন।

| Server0 DNS-এ name | Type | Address |
| --- | --- | --- |
| `www.office.local` | A | `192.168.1.100` |
| `www.coffee.xyz` | A | `192.168.1.99` |

দুই PC-তে **Desktop → IP Configuration → DHCP** নির্বাচন করুন। `ipconfig` বা সমর্থিত হলে `ipconfig /all` দিয়ে IP/mask/gateway এবং DNS `192.168.1.100` যাচাই করুন; DHCP pool বদলালে client lease renew করতে হতে পারে। PC থেকে `ping 192.168.1.100` ও `ping 192.168.1.99` চালান। Browser-এ প্রথমে `http://192.168.1.100` ও `http://192.168.1.99`, পরে `http://www.office.local` ও `http://www.coffee.xyz` খুলুন। দুই server-এর পৃথক heading প্রত্যাশিত; প্রকৃত ফল লিখুন।

**Host Name Unresolved হলে:** নামের বানান, PC-র DNS IP, Server0-এর static IP ও DNS service On, A record-এর সঠিক address এবং client–DNS path পরীক্ষা করুন। IP দিয়ে page চলে কিন্তু নাম দিয়ে না চললে DNS/configuration আলাদা পরীক্ষা করুন। IP দিয়েও page না এলে link, server IP ও HTTP service দেখুন; ping ICMP filter হতে পারে, তাই ping failure একা HTTP failure প্রমাণ নয়। DNS ঠিক থাকলেও target server-এর HTTP বন্ধ থাকলে page আসবে না।

**এক IP-তে একাধিক নাম:** চাইলে Server0 DNS-এ `www.shop.xyz` → `192.168.1.100` যোগ করে একই server-এ নাম দুটি পরীক্ষা করুন। এই সাধারণ Packet Tracer server setup-এ একই default `index.html` দেখা যেতে পারে; DNS A record নিজে আলাদা website তৈরি করে না। বাস্তব web server hostname-based virtual hosting দিয়ে একই IP-তে পৃথক site পরিবেশন করতে পারে, তাই এটি সার্বজনীন সীমা নয়। কোনো ফল simulator-এ এখানে চালিয়ে নিশ্চিত করা হয়নি।

## ৭. কুইজ

<details><summary>১. DNS ও DHCP-এর কাজ কীভাবে আলাদা?</summary>

DHCP IP configuration দেয়; DNS নাম থেকে address খুঁজতে সাহায্য করে।
</details>
<details><summary>২. A record সাধারণত কী নির্দেশ করে?</summary>

একটি নামের IPv4 address।
</details>
<details><summary>৩. DNS-এ দুটি নাম একই IP-তে দিলে কি দুটি আলাদা website নিশ্চিত?</summary>

না; আলাদা content পরিবেশনের server configuration ও simulator support আলাদাভাবে যাচাই করতে হবে।
</details>
<details><summary>৪. `http://192.168.10.10` কাজ করে কিন্তু নাম কাজ না করলে আগে কী দেখবেন?</summary>

Client DNS address, DNS service ও সঠিক A record।
</details>
<details><summary>৫. এই HTTP lab কি TLS encryption প্রমাণ করে?</summary>

না; এখানে HTTP ব্যবহার করা হয়েছে, HTTPS/TLS নয়।
</details>

[← আগের অধ্যায়](09-dhcp-dora.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](11-ftp-email-shared-printer.md)
