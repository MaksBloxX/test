Language: [বাংলায় পড়ুন](../../../course/02-ipv4-subnetting/06-subnetting-basics.md) | **English**

# 06. Subnetting Basics

**Module:** 02 — IPv4 and Subnetting  
**Time:** About 90 minutes  
**Prerequisites:** [IPv4 Addressing](05-ipv4-addressing.md)  
**Lab:** [Subnet tester Packet Tracer file](../../../labs/pkt/practice/ip-subnet-tester.pkt), or build the topology below yourself.

## Learning objectives

- Calculate prefixes, borrowed bits, block sizes and usable hosts.
- Divide a `/24` into four `/26` subnets.
- Determine network, broadcast and host ranges.
- Test mask changes and the router's role between subnets.

## 1. Why and how subnet?

Subnetting divides a larger IPv4 network into smaller networks. It helps plan separate broadcast domains, address allocation and policies. Increasing the prefix reduces host bits. Borrowing `b` bits from the original prefix creates `2^b` equal-sized subnets. For a conventional `/0`–`/30` subnet with `h = 32 − prefix` host bits, usable hosts are `2^h − 2`.

Exceptions: on a point-to-point link, both `/31` addresses may be used under RFC 3021; `/32` represents a single host address or route. Do not apply the usual network/broadcast subtraction to these cases.

## 2. From /24 to /26

`/24 → /26` borrows 2 bits, producing four subnets. The `/26` mask is `255.255.255.192`; the block size in the fourth octet is `256 − 192 = 64`. Six host bits give `2^6 − 2 = 62` conventional usable hosts per subnet.

```text
192.168.10.0/24
  |-- 192.168.10.0/26      .0   through .63
  |-- 192.168.10.64/26     .64  through .127
  |-- 192.168.10.128/26    .128 through .191
  `-- 192.168.10.192/26    .192 through .255
```

| Network | Usable host range | Broadcast |
| --- | --- | --- |
| `192.168.10.0/26` | `.1–.62` | `.63` |
| `192.168.10.64/26` | `.65–.126` | `.127` |
| `192.168.10.128/26` | `.129–.190` | `.191` |
| `192.168.10.192/26` | `.193–.254` | `.255` |

**Example:** `192.168.10.75/26` lies in the `.64–.127` block; network is `.64`, broadcast `.127`, and host range `.65–.126`. Apply the block-size shortcut to the relevant mask octet; understanding the full mask's consecutive 1 bits and prefix helps prevent mistakes.

## 3. Lab: two subnets on one switch

Connect four PCs to one switch; each has mask `255.255.255.192`. PC-A is `.10`, PC-B `.20`, PC-C `.70` and PC-D `.80` (all prefixed `192.168.10`). Leave gateways blank initially.

```text
A .10/26 --+                         +-- C .70/26
B .20/26 --+---- SW1 (same VLAN) ----+-- D .80/26
             first /26       second /26
```

1. From PC-A run `ping 192.168.10.20` and `ping 192.168.10.70`. The first should succeed locally; there is no gateway for the second. Being in the same VLAN does not mean being in the same IP subnet.
2. Temporarily change all four masks to `255.255.255.0`: as members of one `/24`, they will consider each other local. Test pings again. Change every mask together; mismatched masks can produce confusing asymmetric results. Restore `/26` afterwards.
3. `.0` and `.63` are the first subnet's network and broadcast; do not assign them to real hosts. Check whether your simulator version rejects them.
4. To connect the two `/26` subnets, use two separate router Ethernet interfaces and two separate switches or VLANs. Configure G0/0 `192.168.10.1/26` on the first LAN, G0/1 `192.168.10.65/26` on the second, and host gateways `.1` and `.65` respectively. Match interface names to your model.

```text
Router> enable
Router# configure terminal
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# ip address 192.168.10.1 255.255.255.192
Router(config-if)# no shutdown
Router(config-if)# exit
Router(config)# interface gigabitEthernet 0/1
Router(config-if)# ip address 192.168.10.65 255.255.255.192
Router(config-if)# no shutdown
Router(config-if)# end
Router# show ip interface brief
Router# show ip route
```

Expect both interfaces `up/up` and two connected networks in the routing table. Ping from A to C; an initial packet may time out during ARP. If it fails, check cables, interface state, masks, unique addresses, PC gateways and separate Layer 2 segments.

Check the calculation with Python 3: `python3 scripts/subnet_calculator.py 192.168.10.75/26`. Calculator output is not a Packet Tracer execution.

## Additional practice: different prefixes and boundaries

Splitting `192.168.50.0/24` into `/27` borrows 3 bits, giving eight equal blocks; `/27` mask is `255.255.255.224`, block size `256 − 224 = 32`, and conventional usable hosts `2^5 − 2 = 30`. Calculate yourself first, then check the table:

| Network | Usable hosts | Broadcast |
| --- | --- | --- |
| `192.168.50.0/27` | `.1–.30` | `.31` |
| `192.168.50.32/27` | `.33–.62` | `.63` |
| `192.168.50.64/27` | `.65–.94` | `.95` |
| `192.168.50.96/27` | `.97–.126` | `.127` |
| `192.168.50.128/27` | `.129–.158` | `.159` |
| `192.168.50.160/27` | `.161–.190` | `.191` |
| `192.168.50.192/27` | `.193–.222` | `.223` |
| `192.168.50.224/27` | `.225–.254` | `.255` |

Example: `192.168.50.141/27` lies in `.128–.159`; network `.128`, broadcast `.159`, hosts `.129–.158`. `192.168.50.159` is that subnet's broadcast, not a host or gateway. `192.168.50.140/27` and `.150/27` share a subnet; `.140/27` and `.170/27` are in different subnets and need an appropriate router/gateway to communicate.

Another prefix: `10.20.30.77/29` has mask `255.255.255.248`, block size 8, network `10.20.30.72`, broadcast `.79`, usable `.73–.78`. A conventional `/29` has six usable addresses. A `/31` point-to-point link can use both addresses under special rules; `/32` is a host route—do not apply `2^h − 2` blindly to these cases.

Check calculations in a Python 3 terminal (not an IOS command):

```text
python3 tools/subnet_calculator.py 192.168.50.141/27
python3 tools/subnet_calculator.py 10.20.30.77/29
```

Compare calculator results with your network/broadcast/range calculations. These are mathematical checks, not Packet Tracer connectivity tests.

## 4. Quiz

<details><summary>1. How many equal subnets result from /24 to /26?</summary>

Four; two bits were borrowed.
</details>
<details><summary>2. How many conventional usable hosts are in a /26?</summary>

62.
</details>
<details><summary>3. What is the network for 192.168.10.75/26?</summary>

`192.168.10.64/26`.
</details>
<details><summary>4. Do correctly configured hosts in different subnets on one VLAN normally communicate without a router?</summary>

They normally use a gateway for another subnet; ordinary communication will not work without routing.
</details>
<details><summary>5. Are two addresses always subtracted for /31?</summary>

No; both can be used for point-to-point links under RFC 3021.
</details>

[← Previous lesson](05-ipv4-addressing.md) · [Course index](../README.md) · [Next lesson →](07-vlsm-subnetting.md)
