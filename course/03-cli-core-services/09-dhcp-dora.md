Language: **বাংলা (Default)** | [Switch to English](../../en/course/03-cli-core-services/09-dhcp-dora.md)

# ০৯. DHCP ও DORA

**মডিউল:** ০৩ — Cisco CLI ও Core Services  
**সময়:** প্রায় ৭৫ মিনিট  
**পূর্বশর্ত:** [Router CLI ও প্রথম LAN Lab](08-router-cli-basics.md)  
**ল্যাব ফাইল:** [DHCP `.pkt`](../../labs/pkt/labs/lesson-03-dhcp.pkt); নিচের topology চাইলে নিজেও তৈরি করুন।

## শেখার লক্ষ্য

- DHCP কেন ব্যবহৃত হয় এবং lease, pool ও exclusion ব্যাখ্যা করা।
- DORA বিনিময় ও DHCP-তে gateway ও DNS-এর ভূমিকা বোঝা।
- Router-এ DHCP pool তৈরি করে client-কে address দেওয়া।
- Binding, interface, ping ও client configuration যাচাই করা।
- ভিন্ন subnet-এর DHCP server-এর জন্য relay-এর ধারণা বোঝা।

## ১. DHCP কী?

**Dynamic Host Configuration Protocol (DHCP)** client-কে নির্দিষ্ট সময়ের জন্য IPv4 address ও subnet mask দিতে পারে। Pool-এর সেটিং অনুসারে default gateway, DNS server ও lease time-ও দেওয়া যায়। এতে প্রতিটি PC-তে আলাদা করে address লিখতে হয় না। **Lease** শেষ হওয়ার আগে client সাধারণত renewal চায়; address স্থায়ীভাবে একই থাকবে এমন নিশ্চয়তা নয়।

**Pool** হলো server-এর address ও option-এর configuration। **Exclusion** নির্দিষ্ট address DHCP বরাদ্দ থেকে বাদ রাখে, যেমন router gateway ও static server-এর address। Exclusion নিজে কোনো device-এ address configure করে না। IPv4 DHCP সাধারণত server-এর UDP port 67 ও client-এর UDP port 68 ব্যবহার করে।

## ২. DORA: চারটি মূল ধাপ

```text
Client                        DHCP server
  |---- Discover ----------------->|  available server খোঁজে
  |<--- Offer ---------------------|  একটি address প্রস্তাব
  |---- Request ------------------>|  প্রস্তাব গ্রহণের অনুরোধ
  |<--- Acknowledgment (ACK) ------|  lease নিশ্চিত
```

প্রথমবার address না থাকা client সাধারণত broadcast দিয়ে Discover পাঠায়। Offer ও ACK-এর delivery পরিস্থিতি ও client flag অনুযায়ী broadcast বা unicast হতে পারে। একাধিক server offer দিলে client সাধারণত একটি বেছে Request পাঠায়। Server অনুরোধ প্রত্যাখ্যান করলে DHCPNAK পাঠাতে পারে; renewal সবসময় সম্পূর্ণ DORA পুনরাবৃত্তি নয়।

## ৩. Lab: router-কে DHCP server করা

একটি Cisco 1941 router, একটি 2960 switch ও দুটি PC নিন। Model অনুযায়ী router interface নাম পরিবর্তন হতে পারে। Copper straight-through দিয়ে router G0/0 → switch G0/1, PC0 → Fa0/1 এবং PC1 → Fa0/2 যুক্ত করুন।

```text
                    R1 G0/0: 192.168.10.1/24
                     DHCP pool: OFFICE
                              |
                             SW1
                           /     \
                        PC0       PC1
                       DHCP      DHCP
```

| সেটিং | মান |
| --- | --- |
| Subnet | `192.168.10.0/24` |
| Router gateway | `192.168.10.1` |
| DHCP থেকে বাদ | `192.168.10.1`–`192.168.10.20` |
| DNS option | `192.168.10.10` — উদাহরণ; এই lab-এ DNS server তৈরি করা হচ্ছে না |
| Lease | ১ দিন |

### Router configuration

Router-এর CLI-তে initial dialog এলে `no` দিন। User EXEC থেকে নিচের command চালান; prompt command-এর অংশ নয়। প্রথমে interface নাম topology-এর সঙ্গে মিলিয়ে নিন।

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
lease 1
end
copy running-config startup-config
```

`network` pool-এর subnet নির্ধারণ করে; `default-router` client-এর gateway option এবং `dns-server` DNS option দেয়। একটি DNS address বিতরণ করলেই DNS service চালু হয় না। নাম resolve করতে চাইলে ওই address-এ আলাদা DNS server configure করতে হবে; পরবর্তী অধ্যায়ে DNS নিয়ে আলোচনা হবে। Save করার filename prompt এলে ডিফল্ট গ্রহণ করুন।

### Client configuration ও যাচাই

1. প্রতিটি PC-তে **Desktop → IP Configuration → DHCP** নির্বাচন করুন। Link up হওয়া ও address পাওয়ার জন্য অপেক্ষা করুন।
2. PC0-এর **Desktop → Command Prompt**-এ চালান:

```text
ipconfig /all
ping 192.168.10.1
```

Simulator version অনুযায়ী `ipconfig /all` সমর্থিত না হলে `ipconfig` ব্যবহার করুন। প্রত্যাশা: `192.168.10.21` বা তার পরের কোনো অব্যবহৃত usable address, mask `255.255.255.0`, gateway `192.168.10.1` এবং নির্ধারিত DNS option। নির্দিষ্ট `.21` কোন PC পাবে তা নিশ্চিত নয়। প্রথম ping-এর একটি packet ARP-এর জন্য timeout হতে পারে।
3. Router-এর privileged EXEC mode-এ পরীক্ষা করুন:

```text
show ip interface brief
show ip dhcp pool
show ip dhcp binding
show ip dhcp server statistics
```

G0/0 `up/up`, OFFICE pool-এর address utilization এবং client binding দেখুন। Exact output ও command support device/version অনুযায়ী ভিন্ন হতে পারে। Simulation mode-এ DHCP filter ও **Capture/Forward** দিয়ে Discover, Offer, Request ও ACK লক্ষ্য করুন; বিদ্যমান lease থাকলে reset/renew করার পর নতুন বিনিময় দেখা যেতে পারে।

## ৪. অন্য subnet-এ DHCP server: relay

প্রাথমিক DHCP Discover broadcast সাধারণত router পেরিয়ে যায় না। Server অন্য subnet-এ হলে client-facing router interface-এ `ip helper-address <server-ip>` দিয়ে DHCP relay configure করা যায়। Remote server-এ client subnet-এর উপযুক্ত pool এবং router/server-এর মধ্যে ও ফেরার সঠিক route থাকতে হবে। এটি আলাদা topology-র উদাহরণ; উপরের local-server lab-এ helper লাগবে না।

```text
! উদাহরণ মাত্র: client LAN gateway interface-এ, উপরের lab-এ নয়
interface gigabitEthernet 0/0
ip helper-address 192.168.20.10
```

IOS-এ `ip helper-address` কেবল DHCP নয়, default-এ আরও কিছু UDP broadcast relay করতে পারে; বাস্তব network-এ নিরাপত্তা ও device documentation বিবেচনা করুন।

### হাতে-কলমে relay lab: DHCP server অন্য subnet-এ

এটি উপরের local-DHCP lab থেকে **আলাদা topology**। দুটি 1941 router, একটি switch ও PC0 নিন। R1 G0/0 → switch → PC0; R1 G0/1 → R2 G0/0। Model অনুযায়ী port ও cable যাচাই করুন। R2 এখানে DHCP server; এটি প্রথম lab-এর router pool নয়।

```text
PC0 (DHCP) -- SW1 -- R1 G0/0 .1      R1 G0/1 .1 ---- .2 R2 G0/0
                     192.168.10.0/24      192.168.20.0/24       DHCP pool: 192.168.10.0/24
```

| Device | Interface / address | ভূমিকা |
| --- | --- | --- |
| PC0 | DHCP | `192.168.10.0/24` থেকে lease নেবে |
| R1 | G0/0 `192.168.10.1/24` | Client gateway ও relay |
| R1 | G0/1 `192.168.20.1/24` | R2-র দিকে directly connected |
| R2 | G0/0 `192.168.20.2/24` | Remote DHCP server ও return route |

প্রথমে **R1 CLI**-তে client-facing interface-এ helper বসান:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.10.1 255.255.255.0
 ip helper-address 192.168.20.2
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 192.168.20.1 255.255.255.0
 no shutdown
 exit
end
show ip interface brief
ping 192.168.20.2
```

এরপর **R2 CLI**-তে remote client subnet-এর pool ও R1-এর দিকে return route দিন:

```text
enable
configure terminal
hostname R2
interface gigabitEthernet 0/0
 ip address 192.168.20.2 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.10.1 192.168.10.20
ip dhcp pool REMOTE
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 exit
ip route 192.168.10.0 255.255.255.0 192.168.20.1
end
show ip interface brief
show ip route
show ip dhcp pool
```

R1-এ প্রথম ping R2 এখনও configure না থাকলে ব্যর্থ হতে পারে; R2 configure করে আবার চালান। PC0 → **Desktop → IP Configuration → DHCP**, তারপর Command Prompt-এ `ipconfig`। Expect: `192.168.10.0/24`-এ `.1–.20`-এর বাইরের lease, gateway `192.168.10.1`। নির্দিষ্ট lease সংখ্যা ধরে নেবেন না; পুরোনো lease বা simulator version-এর কারণে ভিন্ন হতে পারে। R2-তে `show ip dhcp binding` ও `show ip dhcp pool`, R1-এ `show running-config` ও `show ip interface brief` দেখুন। PC0 থেকে gateway এবং `192.168.20.2` ping পরীক্ষা করুন। সফল হলে উভয় router-এ `copy running-config startup-config` দিয়ে save করুন।

Relay client-এর broadcast request গ্রহণ করে server-এ forward করে এবং client-facing subnet-এর তথ্য যোগ করে; server সেই subnet-এর pool থেকে lease বেছে নেয়। R2-র return route না থাকলে relay interface-এ reply ফেরার পথ নাও থাকতে পারে। Lease না এলে link/VLAN, helper **client-facing** interface-এ আছে কি না, R2 pool network, exclusion, return route ও DHCP service দেখুন। PC-তে `169.254.x.x` DHCP failure-এর ইঙ্গিত হতে পারে, কিন্তু একে একা root cause মনে করবেন না। DHCP discovery প্রথমে link/STP convergence-এর সময় ব্যর্থ হলে পুনরায় চেষ্টা করুন। এই lab Packet Tracer-এ এখানে চালানো হয়নি।

## ৫. সমস্যা সমাধান

- **Address পাওয়া যাচ্ছে না:** PC-তে DHCP নির্বাচিত, link up, router interface `no shutdown`, pool network/mask সঠিক এবং address অবশিষ্ট আছে কি না দেখুন।
- **169.254.x.x দেখা যায়:** এটি DHCP lease নয়; কিছু client DHCP ব্যর্থ হলে IPv4 link-local address ব্যবহার করে। Server, cable ও VLAN যাচাই করুন।
- **ভুল gateway বা DNS:** pool-এর `default-router` ও `dns-server` দেখুন; পরিবর্তনের পর client lease renew করতে হতে পারে।
- **ভিন্ন subnet থেকে lease নেই:** relay, সঠিক server IP, server pool এবং উভয় দিকের routing পরীক্ষা করুন।
- **IP ping চলে, নাম চলে না:** DHCP থেকে পাওয়া DNS address-এ সত্যিই DNS service ও record আছে কি না যাচাই করুন।

## ৬. কুইজ

<details><summary>১. DORA-এর পূর্ণরূপ কী?</summary>

Discover, Offer, Request, Acknowledgment।
</details>
<details><summary>২. DHCP exclusion কি router interface-এ IP সেট করে?</summary>

না; এটি pool থেকে address বরাদ্দ বাদ দেয়। Interface আলাদাভাবে configure করতে হয়।
</details>
<details><summary>৩. DHCP client-কে gateway দেওয়ার IOS pool command কী?</summary>

`default-router`।
</details>
<details><summary>৪. Client-এর lease কোন router command-এ দেখা যায়?</summary>

`show ip dhcp binding`।
</details>
<details><summary>৫. DHCP server অন্য subnet-এ হলে কোন ব্যবস্থা লাগতে পারে?</summary>

Client-facing interface-এ DHCP relay, যেমন `ip helper-address`; সঠিক pool ও routing-ও দরকার।
</details>

[← আগের অধ্যায়](08-router-cli-basics.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](10-dns-http-server.md)
