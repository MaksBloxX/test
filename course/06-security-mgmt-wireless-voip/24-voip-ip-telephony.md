Language: **বাংলা (Default)** | [Switch to English](../../en/course/06-security-mgmt-wireless-voip/24-voip-ip-telephony.md)

# ২৪. VoIP ও IP Telephony

**মডিউল:** ০৬ — Security, Management, Wireless ও VoIP  
**সময়:** প্রায় ১২০ মিনিট  
**পূর্বশর্ত:** [DHCP](../03-cli-core-services/09-dhcp-dora.md), [VLAN ও Trunk](../04-switching-l2-security/13-trunk-inter-vlan-roas.md)  
**ল্যাব ফাইল:** নতুন `.pkt` নেই; Packet Tracer-এ নিজে তৈরি করুন।

## শেখার লক্ষ্য

- Voice VLAN, data VLAN ও IP phone-এর ভূমিকা ব্যাখ্যা করা।
- DHCP Option 150 ও CME registration-এর মৌলিক কাজ বোঝা।
- Phone-facing switch port ও router trunk configure করা।
- IP lease, extension registration ও call আলাদাভাবে যাচাই করা।
- Simulator ও model support-এর সীমা শনাক্ত করা।

## ১. VoIP কীভাবে কাজ করে?

**Voice over IP (VoIP)** IP network ব্যবহার করে voice communication বহন করে। একটি IP phone-এর power, network address, call-control configuration ও registered extension দরকার হতে পারে। এই lab-এ Cisco Unified Communications Manager Express (**CME**) router-এ ছোট call-control system হিসেবে ব্যবহৃত হয়। IP পাওয়া, extension register হওয়া এবং call connected হওয়া **তিনটি পৃথক ফল**।

**Voice VLAN** phone traffic আলাদা করে; phone-এর সঙ্গে যুক্ত PC-এর data traffic অন্য access VLAN ব্যবহার করতে পারে। এই উদাহরণে DHCP **Option 150** ফোনকে TFTP configuration server-এর address দেয়। `ephone-dn` dialable directory number নির্ধারণ করে; `ip source-address` এখানে CME-এর call-control source নির্ধারণ করে। বাস্তব voice deployment-এ quality of service, emergency calling, authentication ও নিরাপত্তার আরও পরিকল্পনা লাগে।

```text
PC0 -- Phone0 (PC port)
       Phone0 (Switch port) -- Fa0/1 [SW1] G0/1 == trunk == Fa0/0 [R1/CME]
       Phone1 (Switch port) -- Fa0/2     data VLAN 10 / voice VLAN 20
                                              DHCP option 150 -> R1 voice IP
```

## ২. Topology ও address plan

Packet Tracer-এ একটি **2811 router**, একটি 2960 switch, দুটি **7960 IP Phone** এবং optional একটি PC নিন। SW1 G0/1 → R1 Fa0/0 trunk; SW1 Fa0/1–2 → phone-এর **Switch** port। Optional PC0 phone-এর **PC** port-এ যুক্ত হবে। Device/model অনুযায়ী cable ও interface বাছুন।

| Device | Address / mask | উদ্দেশ্য |
| --- | --- | --- |
| R1 Fa0/0.10 | `192.168.10.1 / 255.255.255.0` | Data VLAN gateway |
| R1 Fa0/0.20 | `192.168.20.1 / 255.255.255.0` | Voice gateway ও lab TFTP/CME address |
| Phone0, Phone1 | Voice DHCP: `.21` বা পরবর্তী available address | Gateway `192.168.20.1`; extension `1001`, `1002` |
| Optional PC0 | `192.168.10.10 / 255.255.255.0` | Gateway `192.168.10.1`; static IP |

Phone power না পেলে Physical tab-এ compatible power adapter যুক্ত করুন। Phone কোন extension আগে পাবে registration order অনুযায়ী বদলাতে পারে; screen না দেখে Phone0-কে `1001` ধরে নেবেন না।

## ৩. SW1 configure করুন

Switch CLI-তে user EXEC থেকে:

```text
enable
configure terminal
hostname SW1
vlan 10
name DATA
exit
vlan 20
name VOICE
exit
interface gigabitEthernet 0/1
switchport mode trunk
switchport trunk allowed vlan 10,20
no shutdown
exit
interface range fastEthernet 0/1 - 2
switchport mode access
switchport access vlan 10
switchport voice vlan 20
spanning-tree portfast
no shutdown
end
copy running-config startup-config
```

Phone-facing Fa0/1–2 **access port**, inter-switch trunk নয়: phone voice VLAN 20 ব্যবহার করতে পারে এবং PC data VLAN 10 ব্যবহার করে। `spanning-tree portfast` কেবল উপযুক্ত endpoint-facing port-এ ব্যবহার করুন; switch-to-switch link-এ বিনা পরিকল্পনায় নয়। Save prompt এলে default filename গ্রহণ করুন।

## ৪. R1: ROAS, DHCP ও CME

Router CLI-তে initial dialog এলে `no` দিন। এই example **2811 Fa0/0** ধরে; model অনুযায়ী interface ও command support যাচাই করুন।

```text
enable
configure terminal
hostname R1
interface fastEthernet 0/0
no ip address
no shutdown
exit
interface fastEthernet 0/0.10
encapsulation dot1Q 10
ip address 192.168.10.1 255.255.255.0
exit
interface fastEthernet 0/0.20
encapsulation dot1Q 20
ip address 192.168.20.1 255.255.255.0
exit
ip dhcp excluded-address 192.168.20.1 192.168.20.20
ip dhcp pool VOICE
network 192.168.20.0 255.255.255.0
default-router 192.168.20.1
option 150 ip 192.168.20.1
exit
telephony-service
max-ephones 2
max-dn 2
ip source-address 192.168.20.1 port 2000
auto assign 1 to 2
exit
ephone-dn 1
number 1001
exit
ephone-dn 2
number 1002
end
copy running-config startup-config
```

`option 150` ফোনকে lab-এর TFTP/CME address জানায়; সেটি নিজে extension registration বা call-এর প্রমাণ নয়। Device-এ `telephony-service` mode-এ `create cnf-files` সমর্থিত হলে প্রয়োজন অনুসারে ব্যবহার করতে পারেন; unsupported হলে জোর করে সফল দাবি করবেন না। এই configuration-এ data VLAN-এর জন্য DHCP pool নেই, তাই optional PC-তে static address দিন।

## ৫. যাচাই: power → lease → registration → call

1. দুই phone-এ power ও switch link আছে কি না দেখুন; **Switch** port-এ cable লাগানো নিশ্চিত করুন।
2. SW1-এ `show interfaces trunk`, `show vlan brief` এবং `show running-config` দিয়ে trunk VLAN 10/20, access VLAN ও voice VLAN command দেখুন। Voice VLAN membership `show vlan brief`-এর port list একা দিয়ে নিশ্চিত করবেন না।
3. R1-এ:

```text
show ip interface brief
show ip dhcp binding
show running-config
```

Fa0/0 ও subinterface status এবং phone-গুলোর `192.168.20.21` বা পরবর্তী lease দেখুন। `show ephone` বা `show telephony-service ephone` model-এ সমর্থিত হলে registration পরীক্ষা করুন; না হলে phone display যাচাই করুন।
4. Phone screen-এ প্রকৃত `1001` ও `1002` কোনটিতে register হয়েছে দেখুন। `1001` থেকে `1002` dial করে ring/connected state এবং বিপরীত দিকের call পরীক্ষা করুন। Packet Tracer-এ বাস্তব audio বা PSTN connectivity দাবি করবেন না।
5. Optional PC0-তে table অনুযায়ী static IP/mask/gateway দিন এবং `ping 192.168.10.1` চালান। Phone call সফল হওয়া data VLAN ping সফলতার প্রমাণ নয়।

## অতিরিক্ত lab: registration ও call আলাদা করে পরীক্ষা

উপরের voice lab-এর একটি saved `.pkt` copy ব্যবহার করুন। DHCP ও CME একসঙ্গে R1-এ বলে এখানে gateway এবং option 150 দুটিই `192.168.20.1`; অন্য topology-তে তারা আলাদা হতে পারে। দুই phone-এর Switch port, adapter, SW1 Fa0/1–2 voice VLAN 20 এবং trunk-এর VLAN 10/20 প্রথমে যাচাই করুন। এই test real telephone বা PSTN নয়।

| ধাপ | পরীক্ষা | নথিবদ্ধ করার ফল |
| --- | --- | --- |
| 1. Power ও link | দুই phone display/link, SW1 `show interfaces trunk` | কোন phone চালু, trunk-এ VLAN 20 আছে কি না |
| 2. DHCP | R1 `show ip dhcp binding`; phone display/menu | Voice subnet lease ও IP; `.21` নির্দিষ্ট phone-এর জন্য নিশ্চিত নয় |
| 3. TFTP/CME | R1 `show running-config`; `option 150 ip 192.168.20.1`, `ip source-address` | Pool ও CME source সঠিক কি না |
| 4. Registration | Phone display-তে extension; device সমর্থন করলে `show ephone` | কোন phone-এ `1001`, কোনটিতে `1002` |
| 5. Call | `1001`-ধারী ফোন থেকে `1002` ডায়াল ও answer; বিপরীত দিকেও | Ring ও connected state, সময় ও ব্যর্থতা |
| 6. Data control | Phone-এর PC port-এ static PC থেকে `ping 192.168.10.1` | আলাদাভাবে data VLAN path |

Phone IP পেলেও extension না এলে pool-এর `option 150`, voice VLAN tagging, CME `max-ephones`, `max-dn`, directory number ও command support দেখুন; configuration বদলের পরে registration-এর সময় দিন। Call না হলে display-তে actual extension ও দুই দিকের registration আগে দেখুন। PC ping ব্যর্থ হলে voice registration সফলতার ওপর নির্ভর না করে access VLAN 10, trunk, PC mask/gateway দেখুন। **Voice VLAN-কে সাধারণ trunk port ধরে নতুন config বসাবেন না।**

R1-এ diagnostics চালান; প্রথম তিনটি স্বাভাবিক IOS command, পরেরটি model-specific:

```text
show ip interface brief
show ip dhcp binding
show running-config
show ephone
```

`show ephone` বা CME command অসমর্থিত হলে ফোনের GUI ও বাকি evidence দিয়ে সীমিত যাচাই করুন; unsupported-কে pass লিখবেন না। উভয় ফোনের display ও ring/answer test না করে call সফল দাবি করবেন না। এখানে Packet Tracer চালানো হয়নি।

## ৬. সমস্যা সমাধান

- **Phone screen বন্ধ:** power adapter, switch link এবং phone-এর সঠিক physical port দেখুন।
- **Voice IP নেই:** voice VLAN, trunk allowed VLAN, router subinterface, DHCP pool ও binding পরীক্ষা করুন।
- **IP আছে, extension নেই:** option 150, CME source, `max-ephones`, `max-dn`, directory number, registration সময় ও simulator support দেখুন।
- **ভুল phone ring করে:** বাস্তবে কোন display-তে কোন extension আছে যাচাই করুন; auto assignment order স্থির নয়।
- **PC gateway ping ব্যর্থ:** data VLAN access, trunk, router subinterface ও PC static IP/gateway আলাদাভাবে দেখুন।

Packet Tracer/IOS edition অনুযায়ী `telephony-service`, `ephone-dn`, optional command ও diagnostic support ভিন্ন হতে পারে। Unsupported বা untested call-কে সফল হিসেবে নথিবদ্ধ করবেন না।

## ৭. কুইজ

<details><summary>১. Option 150 এই lab-এ কী জানায়?</summary>

Phone-কে TFTP configuration server-এর address।
</details>
<details><summary>২. Phone-facing port কি অবশ্যই সাধারণ trunk হিসেবে configure করা হয়?</summary>

না; এই উদাহরণে access port-এ data VLAN ও voice VLAN configure করা হয়েছে।
</details>
<details><summary>৩. DHCP lease পেলেই কি phone call সফল?</summary>

না; extension registration ও বাস্তব call test আলাদাভাবে যাচাই করতে হয়।
</details>
<details><summary>৪. `ephone-dn` এই lab-এ কী নির্ধারণ করে?</summary>

Dialable directory number, যেমন `1001`।
</details>
<details><summary>৫. Phone0 যে সবসময় 1001 পাবে তা কি নিশ্চিত?</summary>

না; auto assignment registration order-এর ওপর নির্ভর করতে পারে।
</details>

[← আগের অধ্যায়](23-wireless-lan-wlc.md) · [কোর্স সূচি](../README.md) · [পরের অধ্যায় →](../07-troubleshooting-practice/25-troubleshooting-methodology.md)
