Language: **বাংলা (Default)** | [Switch to English](../../en/course/06-security-mgmt-wireless-voip/21-acl-nat.md)

# ২১. ACL ও NAT: Filtering এবং Translation

**মডিউল:** ০৬ — Security, Management, Wireless ও VoIP  
**সময়:** প্রায় ১২০ মিনিট  
**পূর্বশর্ত:** [IPv4 Addressing](../02-ipv4-subnetting/05-ipv4-addressing.md), [Static Routing](../05-routing-redundancy-ipv6/17-static-default-routing.md)  
**ল্যাব ফাইল:** এই সমন্বিত lab-এর নতুন `.pkt` নেই; Packet Tracer-এ নিজে তৈরি করুন।

## শেখার লক্ষ্য

- Standard ও extended ACL এবং implicit deny ব্যাখ্যা করা।
- Wildcard mask, ACL direction ও rule order বুঝে traffic filter করা।
- Static NAT, dynamic NAT ও PAT-এর ভূমিকা আলাদা করা।
- একটি router-এ extended ACL ও PAT configure করে ফল যাচাই করা।
- ACL match এবং NAT translation table পৃথকভাবে পরীক্ষা করা।

## ১. ACL: কোন traffic অনুমোদিত?

**Access Control List (ACL)** ordered permit/deny rule-এর তালিকা। IOS সাধারণত প্রথম matching rule-এর সিদ্ধান্ত নেয়; শেষে implicit `deny` থাকে। **Standard IPv4 ACL** প্রধানত source IPv4 address মেলে। **Extended IPv4 ACL** source ও destination ছাড়াও protocol এবং TCP/UDP port দিয়ে নির্দিষ্ট traffic মেলাতে পারে। ACL কোন interface ও কোন দিকে (`in` বা `out`) প্রয়োগ করা হয়েছে তা ফল নির্ধারণ করে।

Wildcard mask-এ `0` bit অবশ্যই মিলবে, `1` bit উপেক্ষিত হবে। উদাহরণ `192.168.10.0 0.0.0.255` হলো `/24`-এর address range। `host 192.168.10.10` একটি address এবং `any` যেকোনো address বোঝায়। ACL নিরাপত্তার একটি অংশ; এটি একাই পূর্ণ firewall নীতি নয়।

একটি standard ACL-এর উদাহরণ `access-list 5 permit 192.168.10.0 0.0.0.255` source range মেলে। এটিকে interface-এ `ip access-group 5 in` দিয়ে প্রয়োগ করলে unmatched traffic implicit deny হবে—সঠিক interface, direction ও প্রয়োজনীয় permit না বুঝে বাস্তব network-এ প্রয়োগ করবেন না।

## ২. NAT ও PAT: কোন address বদলায়?

**NAT** address translation করে; **static NAT** নির্দিষ্ট mapping, **dynamic NAT** pool থেকে mapping এবং **PAT/NAT overload** একই translated address-এ বহু flow আলাদা করতে port ব্যবহার করতে পারে। Translation routing বা security policy-এর বিকল্প নয়। NAT configuration-এ ব্যবহৃত ACL traffic filter করার জন্য নয়: সেটি কোন inside source translate হবে তা চিহ্নিত করতে পারে।

```text
PC-A .10 --\
            SW1 -- R1 G0/0 (inside) -- R1 G0/1 (outside) -- Server .10
PC-B .11 --/      192.168.10.1        198.51.100.1        198.51.100.10
                  ACL in + PAT        documentation/test subnet
```

## ৩. Lab: ACL + PAT

একটি router, একটি switch, দুটি PC এবং একটি server নিন। PC দুটো switch-এ ও switch R1 G0/0-এ সংযুক্ত করুন। R1 G0/1 server-এর Ethernet interface-এ যুক্ত করুন; model অনুযায়ী cable ও interface বাছুন। `198.51.100.0/24` documentation/test subnet—এটি বাস্তব internet নয়।

| Device | IP / mask | Gateway |
| --- | --- | --- |
| PC-A | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| PC-B | `192.168.10.11 / 255.255.255.0` | `192.168.10.1` |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | inside |
| R1 G0/1 | `198.51.100.1 / 255.255.255.0` | outside |
| Server | `198.51.100.10 / 255.255.255.0` | `198.51.100.1` |

PC ও server-এ **Desktop → IP Configuration**-এ static IP, mask ও gateway দিন। Server → **Services → HTTP** On করুন এবং `index.html`-এ test text দিন। এই lab HTTP ব্যবহার করে; বাস্তব sensitive data বা credential ব্যবহার করবেন না।

**প্রত্যাশিত policy:** PC-A থেকে server-এর TCP port 80 deny; PC-B থেকে HTTP permit; দুজনের অন্য IP traffic এই উদাহরণে permit। ACL rule শুধু PC-A-এর HTTP পরীক্ষা আটকায়—এটি পুরো server access বন্ধ করে না।

### R1 configuration

Router CLI-তে initial dialog এলে `no` দিন। User EXEC থেকে, model অনুযায়ী interface নাম মিলিয়ে:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
ip nat inside
no shutdown
exit
interface gigabitEthernet 0/1
ip address 198.51.100.1 255.255.255.0
ip nat outside
no shutdown
exit
ip access-list extended BLOCK_A_HTTP
deny tcp host 192.168.10.10 host 198.51.100.10 eq 80
permit ip any any
exit
interface gigabitEthernet 0/0
ip access-group BLOCK_A_HTTP in
exit
access-list 1 permit 192.168.10.0 0.0.0.255
ip nat inside source list 1 interface gigabitEthernet 0/1 overload
end
copy running-config startup-config
```

`BLOCK_A_HTTP` inside interface-এ inbound filter; `access-list 1` শুধু NAT-এর inside source নির্বাচন করে। `permit ip any any` এই lab-এর অন্য IP traffic অনুমোদন করে, production-এর জন্য স্বয়ংক্রিয় সুপারিশ নয়। Save prompt-এ default filename গ্রহণ করুন।

## ৪. যাচাই

1. Router-এ `show ip interface brief` ও `show ip route` দিয়ে interface `up/up` ও দুটি connected network দেখুন। Server-এর gateway `198.51.100.1` কি না যাচাই করুন।
2. PC-A ও PC-B থেকে `ping 198.51.100.10` পরীক্ষা করুন। ICMP deny করা হয়নি; প্রথম packet ARP-এর সময় timeout হতে পারে।
3. উভয় PC browser-এ `http://198.51.100.10` খুলুন। প্রত্যাশা: PC-A-এর HTTP ব্যর্থ, PC-B server page পাবে। Packet Tracer-এ বাস্তবে ফল নিজে পরীক্ষা করুন।
4. Router privileged EXEC-এ:

```text
show access-lists
show ip interface gigabitEthernet 0/0
show ip nat translations
show ip nat statistics
```

Extended ACL-এর deny/permit match counter, G0/0-তে inbound ACL এবং PC-B-এর traffic-এর পর NAT translation খুঁজুন। Dynamic translation সময়ের সঙ্গে expire হতে পারে; traffic পাঠিয়ে আবার দেখুন। `show access-lists`-এ NAT-এর ACL 1-ও দেখা যেতে পারে: তার ব্যবহার interface filter থেকে আলাদা। Output ও feature support model/version অনুযায়ী বদলায়।

## ৫. সমস্যা সমাধান

- **দুই PC-ই HTTP পায় না:** server HTTP On, server IP/gateway, cable, router interface ও PAT configuration দেখুন।
- **PC-A HTTP পাচ্ছে:** ACL rule order, destination/port, interface ও inbound direction এবং match counter যাচাই করুন। Browser cache বা পুরোনো connection থাকলে নতুন request দিন।
- **PC-B page পায় না কিন্তু ping চলে:** HTTP service, ACL permit ও TCP translation দেখুন; ping সাফল্য HTTP সাফল্যের প্রমাণ নয়।
- **Translation table খালি:** inside/outside designation, NAT ACL, overload interface ও নতুন traffic পরীক্ষা করুন।
- কোনো ACL/NAT বাস্তব device-এ বদলানোর আগে অনুমতি, existing policy এবং rollback plan নিশ্চিত করুন।

## ৬. কুইজ

<details><summary>১. ACL rule কোন ক্রমে মেলে?</summary>

ক্রম অনুযায়ী; সাধারণত প্রথম matching rule-এর সিদ্ধান্ত প্রয়োগ হয়।
</details>
<details><summary>২. ACL শেষে কোনো rule না মিললে কী হয়?</summary>

Implicit deny প্রযোজ্য হয়।
</details>
<details><summary>৩. Extended ACL কেন ব্যবহার করা হয়েছে?</summary>

নির্দিষ্ট source, destination ও TCP port 80 আলাদা করতে।
</details>
<details><summary>৪. PAT কীভাবে এক address বহু flow-এ ব্যবহার করে?</summary>

Translation-এ port ব্যবহার করে flow আলাদা করতে পারে।
</details>
<details><summary>৫. NAT-এর ACL 1 কি এই lab-এ interface traffic filter?</summary>

না; এটি NAT-এর জন্য inside source নির্বাচন করে। আলাদা extended ACL interface-এ filter করে।
</details>

[← আগের অধ্যায়](../05-routing-redundancy-ipv6/20-ipv6-slaac-routing.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](22-ssh-syslog-ntp.md)
