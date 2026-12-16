Language: **বাংলা (Default)** | [Switch to English](../../en/course/06-security-mgmt-wireless-voip/22-ssh-syslog-ntp.md)

# ২২. SSH, Syslog ও NTP

**মডিউল:** ০৬ — Security, Management, Wireless ও VoIP  
**সময়:** প্রায় ৯০ মিনিট  
**পূর্বশর্ত:** [Router CLI](../03-cli-core-services/08-router-cli-basics.md), [IPv4 Addressing](../02-ipv4-subnetting/05-ipv4-addressing.md)  
**ল্যাব ফাইল:** নতুন `.pkt` নেই; Packet Tracer-এ topology তৈরি করুন। অতিরিক্ত SSH সমস্যা অনুশীলন: [fault script](../../labs/faults/broken-06-ssh-lockout.ios)।

## শেখার লক্ষ্য

- SSH, NTP ও Syslog-এর পৃথক কাজ ব্যাখ্যা করা।
- Local user ও SSHv2 দিয়ে router remote access configure করা।
- NTP synchronization ও কেন্দ্রীয় Syslog যাচাই করা।
- Syslog severity এবং lab credential-এর সীমা বোঝা।

## ১. তিনটি management service

**SSH** encrypted remote CLI session দেয়; সাধারণ Telnet session encrypted নয়। **NTP** device clock একটি নির্ধারিত time source-এর সঙ্গে synchronize করতে সাহায্য করে। **Syslog** event message স্থানীয়ভাবে বা কেন্দ্রীয় server-এ পাঠাতে পারে; সময় সঠিক থাকলে একাধিক device-এর event মিলিয়ে দেখা সহজ হয়। SSH সাধারণত TCP 22, NTP UDP 123 এবং প্রচলিত Syslog UDP 514 ব্যবহার করে।

```text
Admin PC -- SSH/TCP 22 --> R1 -- NTP/UDP 123 --> Server0
                            `--- Syslog/UDP 514 --> Server0
```

সাধারণ UDP Syslog ও এখানে দেখানো unauthenticated NTP-কে নিজে থেকেই encrypted বা authenticated ভাববেন না। বাস্তব network-এ management network, access policy, উপযুক্ত authentication ও নিরাপদ logging পরিকল্পনা করতে হয়।

## ২. Lab topology ও IP plan

একটি 1941 router, একটি 2960 switch, একটি admin PC ও একটি server নিন। Router G0/0, PC এবং server-কে switch-এর পৃথক port-এ copper straight-through cable দিয়ে যুক্ত করুন। Interface নাম model অনুযায়ী মিলিয়ে নিন।

| Device | IPv4 / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| Admin PC | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| Server0 | `192.168.10.100 / 255.255.255.0` | `192.168.10.1` |

PC ও server-এর **Desktop → IP Configuration**-এ table অনুযায়ী address দিন। এই topology একই subnet-এ; gateway অন্য network-এ যাওয়ার উদাহরণ, এখানে internet route তৈরি করা হয়নি।

## ৩. Router interface ও SSH configuration

Router CLI-তে initial dialog এলে `no` দিন। নিচের password **শুধু বিচ্ছিন্ন lab-এর জন্য**; বাস্তবে আলাদা শক্তিশালী secret ও অনুমোদিত credential management ব্যবহার করুন। User EXEC থেকে চালান:

```text
enable
configure terminal
hostname R1
ip domain-name lab.example.test
no ip domain-lookup
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
no shutdown
exit
username labadmin privilege 15 secret LabOnly-ChangeMe123
```

এখন একই global configuration mode-এ নিচের command দিন:

```text
crypto key generate rsa
```

RSA modulus জানতে চাইলে supported হলে `2048` দিন। Packet Tracer/model ছোট maximum বা ভিন্ন prompt দিতে পারে; device support ও নিরাপত্তা নীতি যাচাই করুন। Key তৈরি হওয়ার পরে:

```text
ip ssh version 2
line vty 0 4
login local
transport input ssh
exec-timeout 5 0
logging synchronous
end
```

`login local` local user database ব্যবহার করে; `transport input ssh` **এই নির্বাচিত VTY line-গুলোতে** SSH অনুমোদন করে। অন্য VTY line থাকলে সেগুলো আলাদাভাবে পর্যালোচনা করতে হবে। `logging synchronous` console output পড়তে সুবিধা দেয়, security control নয়। এই সংক্ষিপ্ত উদাহরণ একটি সম্পূর্ণ production hardening checklist নয়।

## ৪. SSH যাচাই

Router-এ privileged EXEC থেকে:

```text
show ip interface brief
show ip ssh
show running-config
```

G0/0 up/up এবং SSHv2 enabled কি না দেখুন। Running configuration-এ password hash বা secret সংবেদনশীল হতে পারে; public স্থানে শেয়ার করবেন না। PC → **Desktop → Command Prompt**-এ:

```text
ping 192.168.10.1
ssh -l labadmin 192.168.10.1
```

Prompt এলে উপরের lab-only password দিন। Login সফল হলে router prompt দেখা প্রত্যাশিত; শেষ করতে `exit` দিন। SSH client ও key support simulator version অনুযায়ী ভিন্ন হতে পারে। অনুমোদিত lab-এ চাইলে Telnet চেষ্টা করে নির্বাচিত VTY line-এ প্রত্যাখ্যাত হয় কি না যাচাই করুন; কোনো production service scan করবেন না।

## ৫. NTP ও Syslog configuration

Server0 → **Services → NTP** ও **Services → SYSLOG** On করুন; simulator-এ এ service/GUI সমর্থিত কি না দেখুন। Router-এর privileged EXEC থেকে:

```text
configure terminal
ntp server 192.168.10.100
service timestamps log datetime msec
logging host 192.168.10.100
logging trap informational
end
copy running-config startup-config
```

`ntp server` time source নির্ধারণ করে; `service timestamps` log timestamp format করে। `logging host` destination নির্ধারণ করে এবং `logging trap informational` informational ও তার চেয়ে বেশি গুরুতর message পাঠানোর threshold সেট করে। Save prompt এলে default filename গ্রহণ করুন।

### যাচাই

কিছুটা সময় ও simulator support অনুযায়ী router-এ:

```text
show clock
show ntp status
show logging
```

`show ntp status`-এ synchronization বাস্তবে হয়েছে কি না দেখুন; শুধু `ntp server` command থাকা synchronization প্রমাণ করে না। Syslog test-এর জন্য **বিচ্ছিন্ন lab-এ** একটি loopback interface তৈরি করে state বদলান:

```text
configure terminal
interface loopback 99
shutdown
no shutdown
end
```

Server0 → **Services → SYSLOG**-এ event এসেছে কি না, এবং router `show logging`-এ তথ্য দেখুন। Timing, event generation ও GUI support device/version অনুযায়ী ভিন্ন হতে পারে।

## ৬. Syslog severity

| Level | নাম | উদাহরণগত অর্থ |
| --- | --- | --- |
| 0 | Emergency | System unusable |
| 1 | Alert | তাৎক্ষণিক পদক্ষেপ দরকার |
| 2 | Critical | গুরুতর অবস্থা |
| 3 | Error | Error condition |
| 4 | Warning | সতর্কতা |
| 5 | Notification | স্বাভাবিক কিন্তু গুরুত্বপূর্ণ event |
| 6 | Informational | তথ্যমূলক event |
| 7 | Debugging | বিস্তারিত debugging message |

সংখ্যা যত কম, severity তত বেশি। Threshold `informational` সাধারণত level 0–6 অন্তর্ভুক্ত করে, level 7 নয়।

## ৭. সমস্যা সমাধান

- **SSH ব্যর্থ:** PC/router IP ও ping, RSA key, `show ip ssh`, local user এবং সঠিক VTY-তে `login local` ও `transport input ssh` দেখুন।
- **NTP unsynchronized:** server service, IP reachability, সময় এবং `show ntp status` দেখুন; simulator-এর সময় এগোনো বা support সীমিত হতে পারে।
- **Syslog নেই:** server service/IP, `logging host`, severity threshold এবং router-এর event দেখুন।
- **Interface down:** cable, switch port ও router `no shutdown` যাচাই করুন। Configuration/credential পরিবর্তনের আগে বাস্তব device-এ অনুমতি ও recovery access নিশ্চিত করুন।

## অতিরিক্ত lab: SSH lockout শনাক্ত ও console recovery

উপরের SSH baseline আগে সফলভাবে পরীক্ষা করে **আলাদা `.pkt` copy** save করুন। এই fault শুধু বিচ্ছিন্ন simulator-এ করুন; নিশ্চিত local console recovery ছাড়া remote-only device-এ কখনো নয়। R1-এ শুরুতে `show ip ssh`, `show running-config`, `show ip interface brief` এবং PC থেকে `ssh -l labadmin 192.168.10.1`-এর actual ফল রেকর্ড করুন; log-এ secret প্রকাশ করবেন না।

R1-এর **console CLI**-তে fault প্রয়োগ করুন (এটি ইচ্ছাকৃত access বন্ধ করে):

```text
enable
configure terminal
line vty 0 4
 no login local
 transport input none
end
show running-config
```

PC থেকে নতুন SSH connection চেষ্টা করুন এবং `ping 192.168.10.1` দিয়ে network reachability আলাদাভাবে পরীক্ষা করুন। Ping চললেও SSH প্রত্যাখ্যাত হতে পারে। R1 console-এ VTY configuration ও `show ip ssh` দেখুন; শুধু RSA key থাকা authentication বা VTY transport সঠিক প্রমাণ করে না। এই পরীক্ষাটি [broken-lab case 06](../07-troubleshooting-practice/27-broken-labs-challenge.md)-এর সঙ্গেও মেলে।

**Recovery**, একই R1 console-এ, baseline-এর local user/key বিদ্যমান ও অনুমোদিত হলে:

```text
configure terminal
line vty 0 4
 login local
 transport input ssh
end
show ip ssh
show running-config
```

PC থেকে **নতুন** SSH session খুলে লগইন ও `exit` পরীক্ষা করুন; ping, SSH ও console result আলাদা লিখুন। অন্য VTY line বা AAA policy থাকলে সেগুলিও যাচাই করতে হয়। Lab baseline restore হওয়ার পরই প্রয়োজনে `copy running-config startup-config` করুন; fault configuration save করবেন না। Packet Tracer model/version-এ command বা SSH support ভিন্ন হতে পারে; এই run এখানে করা হয়নি।

## ৮. কুইজ

<details><summary>১. সাধারণ Telnet-এর তুলনায় SSH-এর প্রধান সুবিধা কী?</summary>

SSH remote session encrypt করে।
</details>
<details><summary>২. Router-এ local username ব্যবহার করতে VTY-তে কোন command?</summary>

`login local`।
</details>
<details><summary>৩. NTP synchronization যাচাই কোথায়?</summary>

`show ntp status` এবং সময়ের জন্য `show clock`।
</details>
<details><summary>৪. Syslog level 3 ও level 6-এর মধ্যে কোনটি বেশি গুরুতর?</summary>

Level 3 (Error) বেশি গুরুতর।
</details>
<details><summary>৫. `logging host` থাকলেই কি server log পেয়েছে প্রমাণ হয়?</summary>

না; server-এর service ও বাস্তব message receipt পরীক্ষা করতে হবে।
</details>

[← আগের অধ্যায়](21-acl-nat.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](23-wireless-lan-wlc.md)
