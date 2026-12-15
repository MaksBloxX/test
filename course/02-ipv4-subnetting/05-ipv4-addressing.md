Language: **বাংলা (Default)** | [Switch to English](../../en/course/02-ipv4-subnetting/05-ipv4-addressing.md)

# ০৫. IPv4 Addressing

**মডিউল:** ০২ — IPv4 ও Subnetting  
**সময়:** প্রায় ৭০ মিনিট  
**পূর্বশর্ত:** [বাস্তব হার্ডওয়্যার ও কেবলিং](../01-foundations/04-real-hardware-cabling.md)  
**ল্যাব:** Packet Tracer-এ নিচের topology নিজে তৈরি করুন।

## শেখার লক্ষ্য

- IPv4 address, subnet mask ও prefix-এর কাজ ব্যাখ্যা করা।
- Network, host ও broadcast address শনাক্ত করা।
- Private, public ও বিশেষ IPv4 address আলাদা করা।
- একই subnet ও ভিন্ন subnet-এর যোগাযোগ যাচাই করা।

## ১. IPv4 ও subnet mask

IPv4 address হলো ৩২ bit-এর logical address, সাধারণত চারটি decimal octet-এ লেখা হয়; যেমন `192.168.10.25`। প্রতিটি octet-এর মান ০–২৫৫। IP একা network boundary বলে না: **subnet mask** বা prefix length network ও host অংশ নির্ধারণ করে। `/24` মানে প্রথম ২৪ bit mask-এর ১, অর্থাৎ `255.255.255.0`।

```text
IP      192.168.10.25       11000000.10101000.00001010.00011001
Mask    255.255.255.0       11111111.11111111.11111111.00000000
Network 192.168.10.0        11000000.10101000.00001010.00000000
```

Network address বের করতে address ও mask-এর bitwise AND করা হয়। এই `/24`-এ network `192.168.10.0`, broadcast `192.168.10.255` এবং সাধারণ usable host range `.1–.254`। Network ও broadcast address সাধারণ host-এ দেওয়া হয় না; `/31` point-to-point ও `/32` host route-এর বিশেষ ব্যবহার পরবর্তী অধ্যায়ে বোঝানো হয়েছে।

## ২. একই subnet নাকি অন্য subnet?

Host নিজের mask ব্যবহার করে destination স্থানীয় কি না নির্ণয় করে। একই subnet হলে IPv4 ARP দিয়ে destination-এর MAC খুঁজে local link-এ পাঠায়। অন্য subnet হলে host সাধারণত নিজের subnet-এর default gateway-এর MAC-এ frame পাঠায়; IP destination দূরের host-ই থাকে। Gateway ও return route ছাড়া দুই দিকের যোগাযোগ নাও হতে পারে।

```text
192.168.10.10/24 -- SW1 -- R1 -- SW2 -- 192.168.20.10/24
                      .1  .1
         192.168.10.1       192.168.20.1
```

## ৩. Private, public ও বিশেষ address

RFC 1918-এর private range: `10.0.0.0/8`, `172.16.0.0/12` (172.16–172.31) এবং `192.168.0.0/16`। এগুলো public internet-এ সরাসরি globally routable নয়; internet access-এর জন্য প্রায়ই NAT ব্যবহৃত হয়। সব non-private address-ই সাধারণ public unicast নয়: বিশেষ-purpose range-ও আছে।

| উদাহরণ | ব্যবহার |
| --- | --- |
| `127.0.0.0/8` | Loopback; যেমন `127.0.0.1` দিয়ে নিজস্ব TCP/IP stack পরীক্ষা। |
| `169.254.0.0/16` | IPv4 link-local; DHCP না পেলে কিছু host স্বয়ংক্রিয়ভাবে ব্যবহার করতে পারে। |
| `0.0.0.0` | অনির্দিষ্ট address; `0.0.0.0/0` আলাদাভাবে default route prefix বোঝায়। |
| `255.255.255.255` | Limited broadcast; সাধারণত local link-এর মধ্যে। |
| `224.0.0.0/4` | IPv4 multicast range। |

## ৪. Packet Tracer lab

দুটি PC, একটি 2960 switch ও একটি router নিন। PC0 → switch Fa0/1, PC1 → Fa0/2 এবং router G0/0 → switch Fa0/24 সংযোগ করুন। Router model অনুযায়ী interface নাম মিলিয়ে নিন।

| Device | IP / mask | Gateway |
| --- | --- | --- |
| PC0 | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| PC1 | `192.168.10.20 / 255.255.255.0` | `192.168.10.1` |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | প্রযোজ্য নয় |

PC-এর Desktop → IP Configuration-এ address দিন; router CLI-তে:

```text
Router> enable
Router# configure terminal
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# ip address 192.168.10.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# end
Router# show ip interface brief
```

PC0 command prompt-এ `ipconfig`, `ping 192.168.10.20` ও `ping 192.168.10.1` চালান। Interface `up/up` ও ping reply প্রত্যাশিত; প্রথম packet ARP-এর কারণে timeout হতে পারে। PC1-এর address সাময়িকভাবে `192.168.20.20/24` করলে একই switch-এ থাকলেও ওই দুই subnet-এর মধ্যে router-এর উপযুক্ত interface/routing ছাড়া যোগাযোগ হবে না। পরীক্ষা শেষে আগের address ফিরিয়ে দিন।

**সমস্যা হলে:** duplicate IP, mask, PC gateway, cable ও router interface-এর `no shutdown` যাচাই করুন। কেবল local ping সফল হওয়া internet connectivity-এর প্রমাণ নয়।

## ৫. কুইজ

<details><summary>১. IPv4 address কত bit?</summary>

৩২ bit।
</details>
<details><summary>২. /24 mask কী?</summary>

`255.255.255.0`।
</details>
<details><summary>৩. 172.31.4.5 কি RFC 1918 private?</summary>

হ্যাঁ, `172.16.0.0/12`-এর মধ্যে।
</details>
<details><summary>৪. 192.168.10.0/24-এর সাধারণ broadcast কী?</summary>

`192.168.10.255`।
</details>
<details><summary>৫. Remote destination-এ local frame সাধারণত কার MAC-এ যায়?</summary>

Default gateway-এর স্থানীয় interface-এর MAC-এ।
</details>

[← আগের অধ্যায়](../01-foundations/04-real-hardware-cabling.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](06-subnetting-basics.md)
