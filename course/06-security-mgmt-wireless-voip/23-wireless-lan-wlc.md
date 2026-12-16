Language: **বাংলা (Default)** | [Switch to English](../../en/course/06-security-mgmt-wireless-voip/23-wireless-lan-wlc.md)

# ২৩. Wireless LAN: Home Wi-Fi ও WLC

**মডিউল:** ০৬ — Security, Management, Wireless ও VoIP  
**সময়:** প্রায় ১২০ মিনিট  
**পূর্বশর্ত:** [DHCP ও DORA](../03-cli-core-services/09-dhcp-dora.md), [VLAN Fundamentals](../04-switching-l2-security/12-vlan-fundamentals.md)  
**ল্যাব ফাইল:** নতুন `.pkt` নেই; নিচের lab দুটি নিজে তৈরি করুন।

## শেখার লক্ষ্য

- SSID, AP, wireless client ও WLC-এর ভূমিকা ব্যাখ্যা করা।
- Home Wi-Fi-তে নিরাপত্তা ও DHCP configure করা।
- Lightweight AP ও WLC-এর সম্পর্ক এবং CAPWAP বোঝা।
- Wireless association, IP এবং gateway আলাদাভাবে যাচাই করা।
- Radio, authentication, DHCP ও controller সমস্যা পৃথক করা।

## ১. Wireless architecture

**SSID** একটি wireless network-এর নাম; client access point (**AP**)-এর সঙ্গে radio-তে associate করে। ছোট নেটওয়ার্কে autonomous AP বা home wireless router স্থানীয়ভাবে Wi-Fi সেটিং পরিচালনা করতে পারে। Enterprise নকশায় **Wireless LAN Controller (WLC)** একাধিক lightweight AP-এর WLAN ও policy কেন্দ্রীয়ভাবে পরিচালনা করতে পারে। Lightweight AP ও controller সাধারণত CAPWAP ব্যবহার করে যোগাযোগ করে; বাস্তব deployment-এ discovery, management, VLAN এবং traffic forwarding mode অনুযায়ী পথ ভিন্ন হতে পারে।

2.4 GHz-এর তুলনায় 5 GHz-এ সাধারণত বেশি channel ও কম পরিসরের trade-off থাকে; বাস্তব range দেয়াল, পরিবেশ ও device-এর ওপর নির্ভর করে। 2.4 GHz-এ 20 MHz channel planning-এ 1, 6 ও 11 একটি প্রচলিত non-overlapping set; দেশভেদে channel নিয়ম মানতে হবে।

```text
Home:       Client ))) [Wireless router: AP + DHCP + gateway]
Enterprise: Client ))) [Lightweight AP] -- switch -- [WLC]
                                       `-- DHCP / wired network
```

WPA2-Personal সাধারণত একটি pre-shared key ব্যবহার করে; enterprise authentication পৃথক নকশা। বাস্তবে device-supported আধুনিক নিরাপত্তা, শক্তিশালী পৃথক passphrase ও অনুমোদিত policy ব্যবহার করুন। নিচের key শুধু বিচ্ছিন্ন lab-এর জন্য।

## ২. Lab A: Home Wi-Fi

একটি WRT300N wireless router, Laptop-PT এবং optional smartphone নিন। এই lab-এ WAN/ISP নেই; কেবল local association ও gateway ping পরীক্ষা হবে।

1. Laptop-এ wireless interface আছে কি না দেখুন। প্রয়োজন হলে **Physical** tab-এ power off করে compatible WPC300N module বসিয়ে আবার power on করুন। Model/version অনুযায়ী module আগেই থাকতে পারে।
2. WRT300N → **GUI → Setup → Basic Setup**-এ LAN IP `192.168.0.1`, mask `255.255.255.0`, DHCP enabled এবং start IP `192.168.0.100` দিন; **Save Settings** করুন।
3. **Wireless → Basic Wireless Settings**-এ SSID `Lab-Home` দিন। **Wireless Security**-তে device-supported WPA2-Personal/AES ও lab-only passphrase `LabOnly-Wifi123` দিন; settings save করুন। Production-এ এই উদাহরণ passphrase ব্যবহার করবেন না।
4. Laptop → **Desktop → PC Wireless**-এ SSID বেছে একই security/key দিয়ে connect করুন। চাইলে smartphone-এর wireless settings-এ একই SSID ও key দিন।
5. Laptop command prompt-এ:

```text
ipconfig
ping 192.168.0.1
```

প্রত্যাশা: client DHCP থেকে `192.168.0.100` বা pool-এর অন্য available address, `/24` mask ও gateway `192.168.0.1` পাবে এবং local gateway ping করবে। কোন client কোন address পাবে নিশ্চিত নয়। প্রথম ping ARP-এর কারণে timeout হতে পারে। Router-এর WAN unplugged থাকলে local ping internet access প্রমাণ করে না।

## ৩. Lab B: WLC ও lightweight AP

এই lab আলাদা topology-তে করুন। WLC-2504 বা সমর্থিত WLC-PT, LAP-PT, 2960 switch, 1941 router, DHCP server, admin PC এবং wireless laptop নিন। সব wired device switch-এ যুক্ত করুন। LAP-এ প্রয়োজনীয় power supply দিন; Packet Tracer-এর 2960 model PoE না দিলে AP-এর **Physical** tab-এ compatible power adapter লাগতে পারে। Device GUI ও WLC/LAP feature simulator version অনুযায়ী ভিন্ন হতে পারে।

```text
Admin PC .10 ----+
DHCP server .5 --+-- SW1 -- WLC management .250
R1 G0/0 .1 ------+       `-- LAP ))) Laptop (DHCP)
                    192.168.10.0/24
```

| Device | IPv4 / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| DHCP server | `192.168.10.5 / 255.255.255.0` | `192.168.10.1` |
| Admin PC | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| WLC management | `192.168.10.250 / 255.255.255.0` | `192.168.10.1` |
| LAP ও laptop | DHCP pool `.50–.149` | `192.168.10.1` |

### Router ও DHCP server

R1 CLI-তে user EXEC থেকে, interface model অনুযায়ী মিলিয়ে:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
no shutdown
end
show ip interface brief
```

Admin PC ও server-এ table অনুযায়ী static IP/mask/gateway দিন। Server → **Services → DHCP**-এ service On, start `192.168.10.50`, mask `/24`, maximum 100 users, gateway `192.168.10.1` ও **WLC Address `192.168.10.250`** (GUI-তে থাকলে) সেট করে save করুন। Pool `.50–.149`-এ `.5`, `.10`, `.250` static address পড়ে না। Discovery বিকল্প ও DHCP option বাস্তব WLC/AP model অনুযায়ী আলাদা হতে পারে।

### WLC, AP ও client

1. WLC management interface-এ table-এর static IP/mask/gateway দিন। LAP power ও switch link up কি না পরীক্ষা করুন।
2. Admin PC থেকে `ping 192.168.10.250` চেষ্টা করুন; এরপর supported WLC management GUI-তে `https://192.168.10.250` খুলুন। Initial wizard এলে model নির্দেশনা অনুযায়ী lab-only admin credential তৈরি করুন; বাস্তব credential কখনো lab-এ দেবেন না।
3. WLC-এর **WLANs**-এ SSID `Lab-Campus` তৈরি ও enable করুন। Supported হলে WPA2-PSK/AES এবং lab-only key `LabOnly-Campus123` দিন, apply করুন। Production-এ এই key ব্যবহার করবেন না।
4. AP DHCP address ও controller খুঁজে join করতে পেরেছে কি না WLC/AP status-এ দেখুন। Join না হলে power, DHCP, discovery ও management reachability ঠিক করুন; connected ধরে নেবেন না।
5. Laptop-এ wireless module থাকলে **PC Wireless** দিয়ে `Lab-Campus`-এ একই key-তে যুক্ত হন। `ipconfig`-এ `.50–.149`-এর address ও gateway এবং `ping 192.168.10.1` যাচাই করুন। GUI, supported security mode বা CAPWAP behavior version অনুযায়ী আলাদা হতে পারে; বাস্তব ফল নিজে নথিবদ্ধ করুন।

## অতিরিক্ত lab: WRT300N-কে LAN access point হিসেবে ব্যবহার

এটি উপরের home-router lab থেকে **আলাদা topology**: এখানে WRT-র WAN/Internet port ব্যবহার করা হবে না, DHCP ও routing দেবে R1। একই subnet-এ একটি router, একটি switch, একটি WRT300N, wired PC ও wireless laptop ব্যবহার করুন। Model/port অনুযায়ী cable বাছুন।

```text
Wired PC .10 -- SW1 -- R1 G0/0 .1 (DHCP)
                 `-- WRT Ethernet 1 LAN .2 ))) Laptop DHCP
                         192.168.30.0/24
```

R1-এর user EXEC থেকে:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.30.1 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.30.1 192.168.30.20
ip dhcp pool WIFI-LAN
 network 192.168.30.0 255.255.255.0
 default-router 192.168.30.1
 exit
end
show ip interface brief
show ip dhcp binding
```

WRT → **GUI → Setup**-এ LAN IP `192.168.30.2/24`, DHCP server **Disabled** করে save করুন। R1 G0/0 ও WRT-এর **Ethernet 1 LAN** আলাদা switch port-এ লাগান; WRT Internet port খালি রাখুন। Wireless settings-এ SSID `Lab-AP`, supported WPA2-Personal/AES ও নিজস্ব lab-only passphrase দিয়ে save করুন। PC-তে `192.168.30.10/24`, gateway `192.168.30.1`; laptop-এ compatible wireless module ও একই SSID/key দিয়ে connect করে DHCP নিন। `.1–.20` exclusion gateway, AP ও wired PC-র static IP সুরক্ষিত রাখে।

Laptop-এ `ipconfig`, `ping 192.168.30.1`, `ping 192.168.30.10`; PC থেকে laptop-এর **প্রকৃত lease**-এ ping করুন। R1-এ `show ip dhcp binding` দিয়ে lease দেখুন। SSID দেখা কিন্তু IP না পেলে association/security, WRT LAN port ও DHCP Off, R1 pool ও switch link যাচাই করুন। GUI/save করার পর address বদলালে management URL নতুন LAN IP হতে পারে। এই lab-এ internet নেই; Wi-Fi association, DHCP ও local ping তিনটি আলাদা ফল। WRT-এর NAT/WAN router mode এ lab-এর নকশা নয়। Packet Tracer-এ এখানে চালানো হয়নি।

## ৪. সমস্যা সমাধান

- **SSID দেখা যায় না:** AP power, radio, WLAN enabled ও AP-controller join দেখুন; client range ও compatible band-ও পরীক্ষা করুন।
- **SSID দেখা যায়, connect হয় না:** security mode, key, client capability ও authentication পরীক্ষা করুন।
- **Associate হয়েছে, IP নেই:** DHCP server/pool, VLAN এবং relay প্রয়োজন কি না দেখুন। এই উদাহরণে একই subnet হওয়ায় relay configure করা হয়নি।
- **IP আছে, gateway ping নেই:** IP/mask/gateway, wireless-to-wired mapping, router interface ও policy পরীক্ষা করুন।
- **WLC GUI বা AP join ব্যর্থ:** management IP, link, AP power, DHCP discovery ও simulator model/version support দেখুন। Local gateway ping-কে internet বা পুরো enterprise deployment-এর প্রমাণ ভাববেন না।

## ৫. কুইজ

<details><summary>১. SSID কী?</summary>

Wireless network শনাক্ত করার নাম।
</details>
<details><summary>২. Lightweight AP ও WLC সাধারণত কোন protocol ব্যবহার করে?</summary>

CAPWAP।
</details>
<details><summary>৩. SSID-তে associate হলেই কি DHCP address নিশ্চিত?</summary>

না; association ও IP configuration আলাদাভাবে যাচাই করতে হয়।
</details>
<details><summary>৪. 2.4 GHz-এ প্রচলিত তিনটি non-overlapping 20 MHz channel কী?</summary>

1, 6 ও 11; স্থানীয় নিয়ম মানতে হবে।
</details>
<details><summary>৫. Lab-এর key কি production-এ ব্যবহার করা উচিত?</summary>

না; production-এ উপযুক্ত শক্তিশালী পৃথক credential ও security policy ব্যবহার করতে হবে।
</details>

[← আগের অধ্যায়](22-ssh-syslog-ntp.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](24-voip-ip-telephony.md)
