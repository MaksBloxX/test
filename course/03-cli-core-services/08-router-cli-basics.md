Language: **বাংলা (Default)** | [Switch to English](../../en/course/03-cli-core-services/08-router-cli-basics.md)

# ০৮. Cisco Router CLI ও প্রথম LAN Lab

**মডিউল:** ০৩ — Cisco CLI ও Core Services  
**সময়:** প্রায় ৭৫ মিনিট  
**পূর্বশর্ত:** [VLSM Subnetting](../02-ipv4-subnetting/07-vlsm-subnetting.md)  
**ল্যাব ফাইল:** [Router CLI basics `.pkt`](../../labs/pkt/labs/lesson-01-router-cli-basics.pkt); চাইলে নিচের topology নিজে তৈরি করুন।

## শেখার লক্ষ্য

- IOS-এর প্রধান CLI mode ও prompt চিনতে পারা।
- Router interface-এ IP address দিয়ে interface চালু করা।
- PC address ও default gateway সেট করে LAN যোগাযোগ পরীক্ষা করা।
- Running configuration যাচাই ও startup configuration-এ সংরক্ষণ করা।
- Interface, cable ও IP-সংক্রান্ত সাধারণ সমস্যা শনাক্ত করা।

## ১. CLI mode ও prompt

Cisco IOS-এ command কোন mode-এ চালানো যাবে তা prompt দেখে বোঝা যায়। নিচের prompt উদাহরণ; এগুলো command-এর অংশ নয়।

```text
Router>                 User EXEC: সীমিত পরীক্ষা
Router#                 Privileged EXEC: show, ping ও save
Router(config)#         Global configuration: hostname ইত্যাদি
Router(config-if)#      Interface configuration: interface-এর IP ও অবস্থা
```

`enable` user EXEC থেকে privileged EXEC-এ যায়। `configure terminal` global configuration খোলে; `interface gigabitEthernet 0/0` নির্দিষ্ট interface বেছে নেয়। `exit` এক ধাপ পেছায় এবং `end` configuration থেকে privileged EXEC-এ ফেরে। Router-এর `hostname` বদলালে prompt-ও বদলায়।

অনেক IOS command-এর দ্ব্যর্থহীন prefix ব্যবহার করা যায়, যেমন `conf t` বা `copy run start`। কোন abbreviation চলবে তা IOS version ও context-এর ওপর নির্ভর করতে পারে; ambiguous হলে পুরো command লিখুন। `?` দিয়ে বর্তমান mode-এ সাহায্য দেখা যায়। শেখার সুবিধায় নিচে পূর্ণ command ব্যবহার করা হয়েছে।

## ২. Topology ও address plan

Packet Tracer-এ একটি Cisco 1941 router, একটি 2960 switch এবং দুটি PC নিন। Model ভিন্ন হলে interface নামও ভিন্ন হতে পারে।

```text
                    R1 G0/0
                 192.168.1.1/24
                        |
                  SW1 Gigabit0/1
                    /         \
               Fa0/1           Fa0/2
                PC0             PC1
           192.168.1.2     192.168.1.3
```

| Device | Port | IPv4 / mask | Gateway |
| --- | --- | --- | --- |
| R1 | G0/0 | `192.168.1.1 / 255.255.255.0` | প্রযোজ্য নয় |
| PC0 | FastEthernet0 | `192.168.1.2 / 255.255.255.0` | `192.168.1.1` |
| PC1 | FastEthernet0 | `192.168.1.3 / 255.255.255.0` | `192.168.1.1` |

Copper straight-through cable দিয়ে PC0 → switch Fa0/1, PC1 → switch Fa0/2 এবং router G0/0 → switch Gigabit0/1 যুক্ত করুন। Switch port সক্রিয় হতে কিছুটা সময় দিন।

## ৩. ধাপে ধাপে configuration

1. Router-এর **CLI** খুলুন। Initial configuration dialog এলে `no` লিখে Enter চাপুন; তারপর user EXEC prompt দেখুন।
2. নিচের command-গুলো router CLI-তে ক্রমানুসারে চালান। Interface নাম আপনার device-এর সঙ্গে মিলিয়ে নিন।

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.1.1 255.255.255.0
no shutdown
end
```

`ip address` interface-এর address ও mask বসায়; `no shutdown` administratively disabled interface চালু করে। এটির পরও cable বা অন্য প্রান্তে সমস্যা থাকলে link up নাও হতে পারে।

3. PC0 ও PC1-এর **Desktop → IP Configuration** থেকে table অনুযায়ী IP, mask ও gateway দিন।
4. Router-এর privileged EXEC mode-এ configuration সংরক্ষণ করুন:

```text
copy running-config startup-config
```

Destination filename নিশ্চিত করতে চাইলে ডিফল্ট গ্রহণ করুন। Running configuration বর্তমানে কার্যকর; startup configuration পরবর্তী boot-এর জন্য সংরক্ষিত। Simulator বা hardware-এর আচরণ এবং storage model অনুযায়ী পার্থক্য থাকতে পারে।

## ৪. যাচাই ও packet flow

Router CLI-তে privileged EXEC mode-এ:

```text
show ip interface brief
show running-config
show ip route
```

`show ip interface brief`-এ G0/0-এর IP `192.168.1.1` এবং status/protocol `up/up` প্রত্যাশিত। `show ip route`-এ interface সক্রিয় থাকলে `192.168.1.0/24` connected route দেখা উচিত। Exact output model ও version অনুযায়ী আলাদা হতে পারে।

PC0-এর **Desktop → Command Prompt**-এ:

```text
ipconfig
ping 192.168.1.1
ping 192.168.1.3
```

উভয় ping-এ reply প্রত্যাশিত; প্রথম packet ARP resolution-এর কারণে timeout হতে পারে, আবার চেষ্টা করুন। একই subnet-এ PC0 → PC1 traffic switch দিয়ে স্থানীয়ভাবে যায়; এই ping-এর জন্য router দরকার নেই। Default gateway অন্য subnet-এ যাওয়ার জন্য দরকার হবে, তবে এই lab-এ অন্য network বা internet route তৈরি করা হয়নি।

### সমস্যা সমাধান

- **Administratively down:** সঠিক router interface-এ `no shutdown` দেওয়া হয়েছে কি না দেখুন।
- **Down/down:** cable, port, অন্য প্রান্ত চালু আছে কি না এবং switch link status দেখুন।
- **Router ping চলে, PC ping চলে না:** PC IP/mask, duplicate address, cable ও switch port পরীক্ষা করুন।
- **PC-to-PC চলে, gateway চলে না:** router interface IP ও status যাচাই করুন।
- শুধু command লেখা সফলতার প্রমাণ নয়; নিজে output ও ping পরীক্ষা করুন। অনুমতি ছাড়া বাস্তব device-এর configuration পরিবর্তন করবেন না।

## অতিরিক্ত lab: running ও startup configuration আলাদা দেখা

উপরের router lab সচল করুন এবং **বিচ্ছিন্ন simulator-এর একটি copy** save করুন। প্রথমে R1-এ `show running-config` ও `show startup-config` দেখুন; startup না থাকলে বা baseline অজানা হলে আগে নিজের সঠিক baseline `copy running-config startup-config` দিয়ে save করুন এবং prompt-এ default filename গ্রহণ করুন। সংবেদনশীল configuration জনসমক্ষে শেয়ার করবেন না।

**শুধু lab-এ** সাময়িক hostname পরিবর্তন করে save না দিয়ে:

```text
enable
configure terminal
hostname TEMP-R1
end
show running-config
show startup-config
```

Running configuration-এ `hostname TEMP-R1`, আগের saved startup-এ `hostname R1` প্রত্যাশিত। Prompt-ও বদলাবে; prompt command-এর অংশ নয়। `show startup-config` সমর্থন/format model অনুযায়ী বদলাতে পারে। Packet Tracer-এর project file save এবং IOS startup configuration save আলাদা কাজ।

Reload করার প্রয়োজন নেই: lab CLI-তে `configure terminal` → `hostname R1` → `end` দিয়ে **running** hostname ফিরিয়ে দুই configuration আবার দেখুন। সঠিক baseline ফিরেছে নিশ্চিত না হওয়া পর্যন্ত `copy running-config startup-config` চালাবেন না; ভুল configuration save করলে সেটিই startup-এ লেখা হবে। এই controlled exercise production-এ করবেন না। এখানে simulator run করা হয়নি।

## ৫. কুইজ

<details><summary>১. `Router>` ও `Router#` কোন mode নির্দেশ করে?</summary>

যথাক্রমে user EXEC ও privileged EXEC।
</details>
<details><summary>২. Interface administratively বন্ধ থাকলে কোন command চালু করতে সাহায্য করে?</summary>

সেই interface configuration mode-এ `no shutdown`।
</details>
<details><summary>৩. কোন command বর্তমান configuration পরবর্তী boot-এর জন্য সংরক্ষণ করে?</summary>

Privileged EXEC-এ `copy running-config startup-config`।
</details>
<details><summary>৪. একই subnet-এর দুই PC-এর ping-এ router কি অপরিহার্য?</summary>

না; ঠিকানা, mask, VLAN ও switch link ঠিক থাকলে স্থানীয় যোগাযোগ সরাসরি হয়।
</details>
<details><summary>৫. Interface-এর IP ও সংক্ষিপ্ত status দেখতে কোন command?</summary>

Privileged EXEC-এ `show ip interface brief`।
</details>

[← আগের অধ্যায়](../02-ipv4-subnetting/07-vlsm-subnetting.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](09-dhcp-dora.md)
