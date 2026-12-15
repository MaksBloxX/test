# CCNA ও Networking Practical: একটি ধারাবাহিক পাঠ্যবই

এই বইটি একেবারে নতুন শিক্ষার্থীর জন্য। প্রতিটি অধ্যায়ে বাংলা ও English ব্যাখ্যা পড়ুন, তারপর অনুশীলন করুন। ক্রমানুসারে পড়লে প্রতিটি নতুন ধারণা আগের অধ্যায়ের ওপর তৈরি হবে। বিস্তারিত configuration, উদাহরণ ও যাচাইয়ের জন্য প্রতিটি অধ্যায়ের শেষে থাকা মূল পাঠ ব্যবহার করুন।

This is one sequential course, from networking fundamentals to an enterprise project. Read the explanation, complete the exercise and use the linked detailed lesson for configurations and additional examples. English explanations in this book are paired with the Bengali text; linked English guides are adaptations rather than complete translations.

![Network learning overview](assets/diagrams/repo-overview.svg)

**যা লাগবে / You need:** Cisco Packet Tracer, একটি computer এবং অনুশীলনের খাতা। কোনো command নিজের lab-এ যাচাই না করে তার ফল ধরে নেবেন না। / You need Packet Tracer, a computer and a notebook. Verify commands in your own lab.

<a id="contents"></a>

## বিষয়সূচি / Contents

- [অধ্যায় 01 / Chapter 01: Network basics](#chapter-01)
- [অধ্যায় 02 / Chapter 02: OSI and TCP/IP](#chapter-02)
- [অধ্যায় 03 / Chapter 03: Ethernet, MAC and ARP](#chapter-03)
- [অধ্যায় 04 / Chapter 04: IPv4 addressing](#chapter-04)
- [অধ্যায় 05 / Chapter 05: Subnetting](#chapter-05)
- [অধ্যায় 06 / Chapter 06: VLSM](#chapter-06)
- [অধ্যায় 07 / Chapter 07: Real network hardware](#chapter-07)
- [অধ্যায় 08 / Chapter 08: Router CLI and first lab](#chapter-08)
- [অধ্যায় 09 / Chapter 09: Static routing](#chapter-09)
- [অধ্যায় 10 / Chapter 10: VLANs](#chapter-10)
- [অধ্যায় 11 / Chapter 11: Trunks and inter-VLAN routing](#chapter-11)
- [অধ্যায় 12 / Chapter 12: Switching, STP and EtherChannel](#chapter-12)
- [অধ্যায় 13 / Chapter 13: DHCP](#chapter-13)
- [অধ্যায় 14 / Chapter 14: DNS and HTTP](#chapter-14)
- [অধ্যায় 15 / Chapter 15: Dynamic routing and OSPF](#chapter-15)
- [অধ্যায় 16 / Chapter 16: Wireless LAN](#chapter-16)
- [অধ্যায় 17 / Chapter 17: SSH, syslog and NTP](#chapter-17)
- [অধ্যায় 18 / Chapter 18: Layer 3 switch and SVI](#chapter-18)
- [অধ্যায় 19 / Chapter 19: Gateway redundancy and HSRP](#chapter-19)
- [অধ্যায় 20 / Chapter 20: IPv6 and routing](#chapter-20)
- [অধ্যায় 21 / Chapter 21: ACL and NAT](#chapter-21)
- [অধ্যায় 22 / Chapter 22: Troubleshooting fundamentals](#chapter-22)
- [অধ্যায় 23 / Chapter 23: Troubleshooting exercises](#chapter-23)
- [অধ্যায় 24 / Chapter 24: Practice with solutions](#chapter-24)
- [অধ্যায় 25 / Chapter 25: Independent practice](#chapter-25)
- [অধ্যায় 26 / Chapter 26: Office network project](#chapter-26)
- [অধ্যায় 27 / Chapter 27: University capstone](#chapter-27)
- [অধ্যায় 28 / Chapter 28: Enterprise capstone](#chapter-28)

<a id="chapter-01"></a>

## অধ্যায় 01 / Chapter 01: Network basics

### বুঝে নিন / Understand

নেটওয়ার্ক হলো সংযুক্ত ডিভাইসের ব্যবস্থা, যেখানে তথ্য ও সেবা আদান-প্রদান হয়। একই LAN-এ switch Ethernet frame পৌঁছায়; ভিন্ন IP network-এর মধ্যে router packet পাঠায়। দূরের LAN যুক্ত হলে সেটি WAN হতে পারে।

A network connects devices to exchange data and services. A switch forwards Ethernet frames within a LAN; a router forwards IP packets between networks. A WAN can connect distant LANs.

### অনুশীলন / Practice

তিনটি PC ও একটি switch বসিয়ে একই subnet-এর দুটি PC-তে ping দিন। Router ছাড়া স্থানীয় যোগাযোগ কেন সম্ভব ব্যাখ্যা করুন। / Connect three PCs to a switch and ping between two on the same subnet. Explain why local traffic needs no router.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](ccna-fundamentals/01-network-basics.md) · [English](en/ccna-fundamentals/01-network-basics.md)

[পরের অধ্যায় / Next chapter](#chapter-02) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-02"></a>

## অধ্যায় 02 / Chapter 02: OSI and TCP/IP

### বুঝে নিন / Understand

OSI model যোগাযোগের কাজকে সাত স্তরে ভাগ করে; TCP/IP model বাস্তব protocol-কে তুলনামূলকভাবে কম স্তরে সাজায়। পাঠানোর সময় data-এর সঙ্গে পর্যায়ক্রমে header যোগ হয় (encapsulation), আর গ্রহণের সময় সেগুলো খোলা হয়।

The OSI model divides communication into seven layers; the TCP/IP model groups real protocols into fewer layers. Encapsulation adds headers as data travels down the stack; the receiving host removes them.

### অনুশীলন / Practice

একটি browser request-এর জন্য application থেকে physical পর্যন্ত পথ লিখুন। / Trace a browser request from application to physical layer.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](ccna-fundamentals/02-osi-tcp-ip.md) · [English](en/ccna-fundamentals/02-osi-tcp-ip.md)

[পরের অধ্যায় / Next chapter](#chapter-03) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-03"></a>

## অধ্যায় 03 / Chapter 03: Ethernet, MAC and ARP

### বুঝে নিন / Understand

Ethernet LAN-এ frame-এর source ও destination MAC থাকে। Switch প্রাপ্ত frame-এর source MAC ও port শিখে forwarding table তৈরি করে। IPv4-এ ARP স্থানীয় next-hop IP-এর জন্য MAC খুঁজে বের করে।

Ethernet frames carry source and destination MAC addresses. A switch learns source MAC addresses on ingress ports. In IPv4, ARP resolves the local next-hop IP to a MAC address.

### অনুশীলন / Practice

Simulation mode-এ প্রথম ping দেখুন: ARP request ও reply-এর পর ICMP কীভাবে যায় লিখুন। / Observe ARP request, reply and ICMP in Simulation mode.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](ccna-fundamentals/03-mac-ethernet-arp.md) · [English](en/ccna-fundamentals/03-mac-ethernet-arp.md)

[পরের অধ্যায় / Next chapter](#chapter-04) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-04"></a>

## অধ্যায় 04 / Chapter 04: IPv4 addressing

### বুঝে নিন / Understand

IPv4 address ৩২ বিটের; subnet mask বলে কোন অংশ network এবং কোন অংশ host। অন্য subnet-এ যেতে host তার default gateway-তে frame পাঠায়। একই LAN-এ প্রতিটি host-এর unique address প্রয়োজন।

An IPv4 address has 32 bits; the mask identifies the network and host portions. For another subnet a host sends the frame to its default gateway. Hosts on the same LAN need unique addresses.

### অনুশীলন / Practice

192.168.10.10/24 ও 192.168.10.20/24 একই subnet কি না নির্ণয় করুন; gateway কবে লাগবে বলুন। / Determine whether the addresses share a subnet and when a gateway is needed.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](ccna-fundamentals/04-ipv4-addressing.md) · [English](en/ccna-fundamentals/04-ipv4-addressing.md)

[পরের অধ্যায় / Next chapter](#chapter-05) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-05"></a>

## অধ্যায় 05 / Chapter 05: Subnetting

### বুঝে নিন / Understand

Subnetting-এ host অংশের কিছু bit ধার নিয়ে ছোট network বানানো হয়। সাধারণ IPv4 subnet-এ usable host গণনা 2^(host bits) − 2; /31 ও /32-এর বিশেষ ব্যবহার আছে।

Subnetting borrows host bits to make smaller networks. A conventional IPv4 subnet has 2^(host bits) − 2 usable host addresses; /31 and /32 have special uses.

### অনুশীলন / Practice

192.168.1.0/24-কে চারটি /26-এ ভাগ করে network, usable range ও broadcast লিখুন। / Divide the /24 into four /26 networks and list network, host range and broadcast.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](ccna-fundamentals/05-subnetting-basics.md) · [English](en/ccna-fundamentals/05-subnetting-basics.md)

[পরের অধ্যায় / Next chapter](#chapter-06) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-06"></a>

## অধ্যায় 06 / Chapter 06: VLSM

### বুঝে নিন / Understand

VLSM-এ প্রয়োজন অনুযায়ী ভিন্ন prefix length ব্যবহার করা হয়। বড় host চাহিদা আগে বরাদ্দ করলে address পরিকল্পনা সহজ হয়; কোনো দুটি subnet overlap করা যাবে না।

VLSM uses different prefix lengths to fit different host requirements. Allocate larger requirements first and ensure that no subnets overlap.

### অনুশীলন / Practice

একটি /24 থেকে ৫০, ২৫ ও ১০ host-এর জন্য subnet পরিকল্পনা করুন। / Allocate subnets for 50, 25 and 10 hosts from one /24.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](ccna-fundamentals/06-subnetting-vlsm.md) · [English](en/ccna-fundamentals/06-subnetting-vlsm.md)

[পরের অধ্যায় / Next chapter](#chapter-07) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-07"></a>

## অধ্যায় 07 / Chapter 07: Real network hardware

### বুঝে নিন / Understand

NIC ডিভাইসকে নেটওয়ার্কে যুক্ত করে, switch LAN-এ সংযোগ দেয় এবং router network-এর মধ্যে পথ বেছে নেয়। Port, cable ও interface label দেখে বাস্তব যন্ত্রের সঙ্গে topology মিলিয়ে নিন।

A NIC connects a device to the network, a switch connects a LAN, and a router selects paths between networks. Identify ports, cables and interface labels before mapping a topology.

### অনুশীলন / Practice

একটি switch, router ও PC-র interface শনাক্ত করে সংযোগের তালিকা বানান। / Identify interfaces on a switch, router and PC and list their connections.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/09-real-hardware.md) · [English](en/lessons/09-real-hardware.md)

[পরের অধ্যায় / Next chapter](#chapter-08) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-08"></a>

## অধ্যায় 08 / Chapter 08: Router CLI and first lab

### বুঝে নিন / Understand

Cisco IOS CLI-তে user EXEC, privileged EXEC এবং configuration mode আলাদা। `enable` দিয়ে privileged mode এবং `configure terminal` দিয়ে configuration mode-এ যান; কাজ শেষে configuration সংরক্ষণ করতে হয়।

Cisco IOS has distinct user EXEC, privileged EXEC and configuration modes. Use `enable` and then `configure terminal`; save the configuration after making changes.

### অনুশীলন / Practice

Packet Tracer-এ router hostname দিন, interface address সেট করুন, `no shutdown` দিন এবং `show ip interface brief` দেখুন। / Set a hostname and interface address, enable the interface and inspect its status.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/01-router-cli-basics.md) · [English](en/lessons/01-router-cli-basics.md)

[পরের অধ্যায় / Next chapter](#chapter-09) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-09"></a>

## অধ্যায় 09 / Chapter 09: Static routing

### বুঝে নিন / Understand

Static route administrator নির্দিষ্ট করে দেয়; router destination network মেলালে নির্ধারিত next hop বা exit interface ব্যবহার করে। দুই দিকের যোগাযোগে ফেরার পথও থাকতে হবে।

A static route is configured by an administrator and directs matching traffic to a next hop or exit interface. Bidirectional communication also requires a return route.

### অনুশীলন / Practice

দুটি router ও দুটি LAN তৈরি করে দুই router-এ বিপরীত LAN-এর route যোগ করুন; `show ip route` ও ping দিয়ে যাচাই করুন। / Build two LANs, configure routes in both directions and verify.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/02-static-routing.md) · [English](en/lessons/02-static-routing.md)

[পরের অধ্যায় / Next chapter](#chapter-10) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-10"></a>

## অধ্যায় 10 / Chapter 10: VLANs

### বুঝে নিন / Understand

VLAN একটি switch-এ আলাদা Layer 2 broadcast domain তৈরি করে। Access port সাধারণত একটি VLAN-এর জন্য ব্যবহৃত হয়; ভিন্ন VLAN-এর মধ্যে যোগাযোগের জন্য Layer 3 routing দরকার।

A VLAN creates a separate Layer 2 broadcast domain on a switch. An access port normally belongs to one VLAN; communication between VLANs requires Layer 3 routing.

### অনুশীলন / Practice

দুটি VLAN তৈরি করে PC port নির্ধারণ করুন। একই VLAN-এর ping এবং ভিন্ন VLAN-এর isolation পরীক্ষা করুন। / Assign PC ports to two VLANs and test connectivity and isolation.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/05-vlan.md) · [English](en/lessons/05-vlan.md)

[পরের অধ্যায় / Next chapter](#chapter-11) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-11"></a>

## অধ্যায় 11 / Chapter 11: Trunks and inter-VLAN routing

### বুঝে নিন / Understand

Trunk এক link দিয়ে একাধিক VLAN বহন করে, সাধারণত 802.1Q tag ব্যবহার করে। Router-on-a-stick-এ router subinterface প্রতিটি VLAN-এর gateway হিসেবে কাজ করতে পারে।

A trunk carries multiple VLANs over one link, typically using 802.1Q tags. With router-on-a-stick, router subinterfaces can serve as VLAN gateways.

### অনুশীলন / Practice

Switch trunk ও router subinterface তৈরি করুন; allowed VLAN, gateway এবং inter-VLAN ping যাচাই করুন। / Configure a trunk and router subinterfaces; check VLANs, gateways and pings.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/06-trunk-inter-vlan.md) · [English](en/lessons/06-trunk-inter-vlan.md)

[পরের অধ্যায় / Next chapter](#chapter-12) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-12"></a>

## অধ্যায় 12 / Chapter 12: Switching, STP and EtherChannel

### বুঝে নিন / Understand

Redundant Layer 2 link loop তৈরি করতে পারে; STP প্রয়োজনীয় port block করে loop এড়ায়। EtherChannel একাধিক compatible physical link-কে logical link হিসেবে ব্যবহার করে। Port security অনুমোদিত MAC সীমিত করতে পারে।

Redundant Layer 2 links can create loops; STP blocks selected ports to prevent them. EtherChannel groups compatible links into a logical link. Port security can restrict allowed MAC addresses.

### অনুশীলন / Practice

Redundant switch link তৈরি করে `show spanning-tree` দেখুন; তারপর compatible port দিয়ে EtherChannel পরীক্ষা করুন। / Inspect STP on redundant links and test an EtherChannel.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/07-switching.md) · [English](en/lessons/07-switching.md)

[পরের অধ্যায় / Next chapter](#chapter-13) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-13"></a>

## অধ্যায় 13 / Chapter 13: DHCP

### বুঝে নিন / Understand

DHCP স্বয়ংক্রিয়ভাবে IP address ও অন্যান্য settings দেয়। সাধারণ বিনিময় হলো Discover, Offer, Request, Acknowledgment (DORA)। Server অন্য subnet-এ থাকলে relay প্রয়োজন হতে পারে।

DHCP automatically supplies an IP address and other settings. The common exchange is Discover, Offer, Request and Acknowledgment (DORA). A relay may be needed across subnets.

### অনুশীলন / Practice

DHCP pool-এ subnet, gateway ও DNS সেট করুন; client lease এবং `show ip dhcp binding` যাচাই করুন। / Configure a pool and verify the client lease and bindings.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/03-dhcp.md) · [English](en/lessons/03-dhcp.md)

[পরের অধ্যায় / Next chapter](#chapter-14) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-14"></a>

## অধ্যায় 14 / Chapter 14: DNS and HTTP

### বুঝে নিন / Understand

DNS নামকে IP address-এ resolve করতে সাহায্য করে। HTTP ব্যবহার করে client server থেকে web resource চায়; DNS সফল হলেও server বা routing সমস্যা থাকলে HTTP ব্যর্থ হতে পারে।

DNS resolves names to IP addresses. HTTP lets a client request a web resource from a server; successful DNS alone does not guarantee HTTP or routing works.

### অনুশীলন / Practice

Packet Tracer server-এ DNS record ও HTTP service চালু করে client থেকে নাম ব্যবহার করে test করুন। / Enable DNS and HTTP on a Packet Tracer server and test by name.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/04-dns-http-server.md) · [English](en/lessons/04-dns-http-server.md)

[পরের অধ্যায় / Next chapter](#chapter-15) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-15"></a>

## অধ্যায় 15 / Chapter 15: Dynamic routing and OSPF

### বুঝে নিন / Understand

Dynamic routing-এ router route তথ্য আদান-প্রদান করে। OSPF cost ব্যবহার করে পথ নির্বাচন করে এবং neighbor সম্পর্ক গড়ে তোলে; interface, area বা network সমস্যা থাকলে adjacency গড়বে না।

Dynamic routing exchanges route information between routers. OSPF selects paths using cost and forms neighbor relationships; interface, area or network problems can prevent adjacency.

### অনুশীলন / Practice

দুটি router-এ single-area OSPF চালু করে `show ip ospf neighbor` ও `show ip route` দেখুন। / Configure single-area OSPF and inspect neighbors and routes.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/13-dynamic-routing-ospf.md) · [English](en/lessons/13-dynamic-routing-ospf.md)

[পরের অধ্যায় / Next chapter](#chapter-16) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-16"></a>

## অধ্যায় 16 / Chapter 16: Wireless LAN

### বুঝে নিন / Understand

Wireless client radio ব্যবহার করে access point-এ যুক্ত হয়। SSID network শনাক্ত করে; authentication ও encryption নিরাপত্তার অংশ। Wireless link কাজ করলেও IP, gateway ও DNS যাচাই করতে হয়।

Wireless clients join an access point over radio. An SSID identifies the network; authentication and encryption help secure it. A working radio link still requires correct IP, gateway and DNS.

### অনুশীলন / Practice

একটি AP বা wireless router-এ SSID ও নিরাপত্তা সেট করে client যুক্ত করুন; address ও ping পরীক্ষা করুন। / Configure an SSID and security, connect a client and test.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/14-wireless-lan.md) · [English](en/lessons/14-wireless-lan.md)

[পরের অধ্যায় / Next chapter](#chapter-17) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-17"></a>

## অধ্যায় 17 / Chapter 17: SSH, syslog and NTP

### বুঝে নিন / Understand

SSH encrypted remote management দেয়; Telnet-এর পরিবর্তে SSH ব্যবহার করা ভালো। Syslog event সংরক্ষণে এবং NTP device clock সমন্বয়ে সাহায্য করে, ফলে লগের সময় বোঝা সহজ হয়।

SSH provides encrypted remote management and is preferable to Telnet. Syslog collects events and NTP synchronizes clocks, making event timestamps easier to interpret.

### অনুশীলন / Practice

একটি test user ও SSH কনফিগার করে remote login যাচাই করুন; লগ ও সময়ও দেখুন। / Configure a test user and SSH, verify remote access, and inspect logs and time.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/15-ssh-syslog-ntp.md) · [English](en/lessons/15-ssh-syslog-ntp.md)

[পরের অধ্যায় / Next chapter](#chapter-18) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-18"></a>

## অধ্যায় 18 / Chapter 18: Layer 3 switch and SVI

### বুঝে নিন / Understand

Multilayer switch-এর SVI হলো VLAN-এর virtual Layer 3 interface। প্রতিটি VLAN-এর SVI-তে gateway address দিয়ে এবং routing চালু করে VLAN-গুলোর মধ্যে যোগাযোগ করানো যায়।

An SVI is a VLAN’s virtual Layer 3 interface on a multilayer switch. Give each SVI a gateway address and enable routing to communicate between VLANs.

### অনুশীলন / Practice

দুটি VLAN ও SVI তৈরি করে `ip routing` চালু করুন; interface status ও cross-VLAN ping দেখুন। / Configure two VLANs and SVIs, enable routing and test.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/16-multilayer-switch-svi.md) · [English](en/lessons/16-multilayer-switch-svi.md)

[পরের অধ্যায় / Next chapter](#chapter-19) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-19"></a>

## অধ্যায় 19 / Chapter 19: Gateway redundancy and HSRP

### বুঝে নিন / Understand

HSRP একাধিক router বা Layer 3 switch দিয়ে একটি virtual gateway দেয়। Active device ব্যর্থ হলে standby দায়িত্ব নিতে পারে; VLAN, addressing ও timer configuration সঠিক হওয়া জরুরি।

HSRP provides a virtual gateway using multiple routers or Layer 3 switches. A standby can take over if the active device fails; VLAN, addressing and timers must be consistent.

### অনুশীলন / Practice

দুটি gateway-তে একই group ও virtual IP সেট করে `show standby brief` দেখুন; একটি interface down করে failover পরীক্ষা করুন। / Configure HSRP, inspect its state and test failover.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/17-hsrp-gateway-redundancy.md) · [English](en/lessons/17-hsrp-gateway-redundancy.md)

[পরের অধ্যায় / Next chapter](#chapter-20) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-20"></a>

## অধ্যায় 20 / Chapter 20: IPv6 and routing

### বুঝে নিন / Understand

IPv6 address ১২৮ বিটের এবং hexadecimal notation-এ লেখা হয়। Link-local address স্থানীয় link-এ ব্যবহৃত হয়; SLAAC router advertisement থেকে address configuration-এ সাহায্য করতে পারে। IPv6-এ broadcast নেই।

IPv6 addresses are 128 bits and written in hexadecimal. Link-local addresses operate on the local link; SLAAC can use router advertisements for address configuration. IPv6 has no broadcast.

### অনুশীলন / Practice

দুটি IPv6 subnet-এ address দিন, routing চালু করুন এবং IPv6 ping ও routing table পরীক্ষা করুন। / Address two IPv6 subnets, enable routing and verify ping and routes.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/18-ipv6-slaac-routing.md) · [English](en/lessons/18-ipv6-slaac-routing.md)

[পরের অধ্যায় / Next chapter](#chapter-21) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-21"></a>

## অধ্যায় 21 / Chapter 21: ACL and NAT

### বুঝে নিন / Understand

ACL ধারাবাহিক rule দিয়ে traffic match করে permit বা deny করে; শেষে implicit deny থাকে। NAT private ও অন্য address-এর মধ্যে translation করতে পারে; PAT বহু flow-কে port দিয়ে আলাদা করে।

An ACL evaluates ordered rules to permit or deny traffic, with an implicit deny at the end. NAT translates addresses; PAT distinguishes many flows using port numbers.

### অনুশীলন / Practice

নির্দিষ্ট traffic block করে অন্য traffic permit করুন; counter ও ping পরীক্ষা করুন। NAT lab-এ translation table দেখুন। / Test an ACL and inspect NAT translations in a lab.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](ccna-fundamentals/07-acl-nat.md) · [English](en/ccna-fundamentals/07-acl-nat.md)

[পরের অধ্যায় / Next chapter](#chapter-22) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-22"></a>

## অধ্যায় 22 / Chapter 22: Troubleshooting fundamentals

### বুঝে নিন / Understand

সমস্যা সমাধানে আগে উপসর্গ ও পরিধি নির্ধারণ করুন, তারপর physical link, IP configuration, gateway, routing ও service ধাপে ধাপে পরীক্ষা করুন। অনুমান না করে প্রতিটি পরিবর্তনের ফল লিখে রাখুন।

Define the symptom and scope, then check physical links, IP settings, gateway, routing and services in order. Record the result of each change instead of guessing.

### অনুশীলন / Practice

একটি link বা gateway ইচ্ছাকৃত ভুল করে `show` ও ping দিয়ে কারণ খুঁজুন; সংশোধনের পর আবার যাচাই করুন। / Introduce a fault, isolate it with show and ping, then retest.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](ccna-fundamentals/08-troubleshooting.md) · [English](en/ccna-fundamentals/08-troubleshooting.md)

[পরের অধ্যায় / Next chapter](#chapter-23) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-23"></a>

## অধ্যায় 23 / Chapter 23: Troubleshooting exercises

### বুঝে নিন / Understand

একই উপসর্গের একাধিক কারণ থাকতে পারে। আগে সমস্যাটি পুনরায় ঘটান, তারপর পরিচিত ভালো configuration-এর সঙ্গে তুলনা করে একবারে একটি পরিবর্তন করুন।

The same symptom can have multiple causes. Reproduce the failure, compare against known-good configuration and change one thing at a time.

### অনুশীলন / Practice

Troubleshooting exercise থেকে একটি সমস্যা বেছে নিয়ে symptom, পরীক্ষা, কারণ ও সমাধান লিখুন। / Document the symptom, tests, cause and fix for one exercise.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/12-problem-solve.md) · [English](en/lessons/12-problem-solve.md)

[পরের অধ্যায় / Next chapter](#chapter-24) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-24"></a>

## অধ্যায় 24 / Chapter 24: Practice with solutions

### বুঝে নিন / Understand

এবার নির্দেশিত practice-এ আগের বিষয়গুলো একত্রে ব্যবহার করুন। সমাধান দেখার আগে topology ও addressing নিজে পরিকল্পনা করুন; পরে নিজের ফলের সঙ্গে নির্দেশিত ফল মিলিয়ে দেখুন।

Use the guided practice to combine earlier concepts. Plan the topology and addressing before looking at a solution, then compare your results.

### অনুশীলন / Practice

সমাধানসহ একটি task নিজে সম্পন্ন করুন এবং প্রতিটি verification command-এর কাজ ব্যাখ্যা করুন। / Complete one guided task and explain each verification command.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/10-practice-lab.md) · [English](en/lessons/10-practice-lab.md)

[পরের অধ্যায় / Next chapter](#chapter-25) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-25"></a>

## অধ্যায় 25 / Chapter 25: Independent practice

### বুঝে নিন / Understand

Independent practice-এ প্রস্তুত configuration ছাড়া প্রয়োজন থেকে নকশা তৈরি করুন। IP plan, port map এবং প্রত্যাশিত traffic আগে লিখলে পরে ভুল খুঁজে পাওয়া সহজ হয়।

In independent practice, design from requirements without a prepared configuration. An IP plan, port map and expected traffic matrix make troubleshooting easier.

### অনুশীলন / Practice

Practice list থেকে একটি task নিন; configuration ও verification evidence নিজের ভাষায় লিখুন। / Complete one task and document configuration and verification evidence.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/11-practice-list.md) · [English](en/lessons/11-practice-list.md)

[পরের অধ্যায় / Next chapter](#chapter-26) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-26"></a>

## অধ্যায় 26 / Chapter 26: Office network project

### বুঝে নিন / Understand

Office project-এ switching, routing, addressing ও services একসঙ্গে কাজ করে। আগে requirements ও address plan তৈরি করুন, তারপর Layer 2, gateway, routing ও services ক্রমান্বয়ে যোগ করুন।

An office project combines switching, routing, addressing and services. Start with requirements and an address plan, then add Layer 2, gateways, routing and services in stages.

### অনুশীলন / Practice

Project topology তৈরি করে প্রতিটি VLAN-এর gateway ও প্রয়োজনীয় service পরীক্ষা করুন। / Build the project and verify each VLAN gateway and required service.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](lessons/08-final-project.md) · [English](en/lessons/08-final-project.md)

[পরের অধ্যায় / Next chapter](#chapter-27) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-27"></a>

## অধ্যায় 27 / Chapter 27: University capstone

### বুঝে নিন / Understand

University capstone-এ বিভাগভিত্তিক subnet ও VLAN নিয়ে একটি campus network পরিকল্পনা করুন। Traffic কোথায় অনুমোদিত আর কোথায় সীমাবদ্ধ থাকবে তা আগেই লিখুন।

In the university capstone, plan a campus network with department subnets and VLANs. Specify which traffic should be allowed or restricted before implementation.

### অনুশীলন / Practice

Address ও VLAN plan থেকে build করুন; একই VLAN, inter-VLAN ও policy test-এর ফল লিখুন। / Build from the plan and record local, inter-VLAN and policy test results.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](ccna-fundamentals/09-capstone-university-lab.md) · [English](en/ccna-fundamentals/09-capstone-university-lab.md)

[পরের অধ্যায় / Next chapter](#chapter-28) · [বিষয়সূচি / Contents](#contents)

<a id="chapter-28"></a>

## অধ্যায় 28 / Chapter 28: Enterprise capstone

### বুঝে নিন / Understand

শেষ প্রকল্পে একাধিক site, redundancy, routing ও services মিলিয়ে পূর্ণ নকশা অনুশীলন করুন। এটি build-along guide: Packet Tracer-এ সব feature বা failover সফল হয়েছে এমন দাবি নয়।

The final project combines multiple sites, redundancy, routing and services. It is a build-along guide, not a claim that every feature or failover has been verified in Packet Tracer.

### অনুশীলন / Practice

Plan অনুযায়ী site-by-site তৈরি করুন এবং খালি verification worksheet-এ নিজের পরীক্ষার ফল লিখুন। / Build site by site and record your own results in the blank verification worksheet.

**বিস্তারিত পাঠ / Detailed lesson:** [বাংলা](capstone/README.md) · [English](en/capstone/README.md)

[Verification worksheet](capstone/VERIFICATION.md) · [বিষয়সূচি / Contents](#contents)

## ব্যবহারের সীমা / Limitations

Illustrated GIF-গুলো Packet Tracer recording নয়। Lessons 16–18, Extra Labs 07–08 এবং enterprise capstone-এর নতুন `.pkt` নেই; নিজে তৈরি ও পরীক্ষা করুন। DAI filtering ও capstone outcomes যাচাই করা হয়নি। / GIFs are illustrations, not Packet Tracer recordings. These topics have no new `.pkt` files; build and verify them yourself. DAI filtering and capstone outcomes are unverified.
