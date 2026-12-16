Language: [বাংলায় পড়ুন](../../../course/02-ipv4-subnetting/07-vlsm-subnetting.md) | **English**

# 07. VLSM: Subnet Planning by Requirement

**Module:** 02 — IPv4 and Subnetting  
**Time:** About 90 minutes  
**Prerequisites:** [Subnetting Basics](06-subnetting-basics.md)  
**Lab:** Build the topology below in Packet Tracer.

## Learning objectives

- Explain VLSM and how it differs from equal-sized subnets.
- Choose prefixes and allocate addresses according to host requirements.
- Check for overlap, network, broadcast and gateway addresses.
- Connect two differently sized subnets through a router and test them.

## 1. What is VLSM?

**Variable Length Subnet Mask (VLSM)** lets you create subnets of different prefix lengths within an allocated address block. If one department needs 50 hosts and another 10, both do not have to receive equally large subnets. Each subnet must stay inside the parent block, start on a valid network boundary and not overlap another subnet.

For a conventional subnet, choose the smallest `h` for which `2^h − 2` meets the requirement, then prefix `32 − h`. Include addresses needed for gateways, printers, servers and future growth. `/31` point-to-point and `/32` have special uses; the conventional host formula does not directly apply to them.

| Prefix | Mask | Total addresses | Conventional usable hosts |
| --- | --- | --- | --- |
| `/25` | `255.255.255.128` | 128 | 126 |
| `/26` | `255.255.255.192` | 64 | 62 |
| `/27` | `255.255.255.224` | 32 | 30 |
| `/28` | `255.255.255.240` | 16 | 14 |
| `/29` | `255.255.255.248` | 8 | 6 |
| `/30` | `255.255.255.252` | 4 | 2 |

## 2. Complete example

From parent block `192.168.10.0/24`, allocate usable addresses for Office 50, Lab 25, Management 10 and a router-to-router link 2. Each host count includes every interface, including gateways. Sort largest to smallest and allocate on the next valid boundary.

1. **50:** `/26` has 62 usable; allocate `.0–.63`.
2. **25:** `/27` has 30 usable; the next boundary is `.64`, so allocate `.64–.95`.
3. **10:** `/28` has 14 usable; the next boundary is `.96`, so allocate `.96–.111`.
4. **2:** A conventional `/30` has 2 usable; the next boundary is `.112`, so allocate `.112–.115`.

```text
192.168.10.0/24
  .0   |-- Office      /26  .0   ... .63
  .64  |-- Lab         /27  .64  ... .95
  .96  |-- Management  /28  .96  ... .111
  .112 |-- WAN         /30  .112 ... .115
  .116 `-- unallocated addresses (for future planning)
```

| Use | Network / prefix | Usable range | Broadcast | Example gateway |
| --- | --- | --- | --- | --- |
| Office | `192.168.10.0/26` | `.1–.62` | `.63` | `.1` |
| Lab | `192.168.10.64/27` | `.65–.94` | `.95` | `.65` |
| Management | `192.168.10.96/28` | `.97–.110` | `.111` | `.97` |
| WAN | `192.168.10.112/30` | `.113–.114` | `.115` | Not applicable |

A gateway is one usable address in its subnet, not additional capacity. For the WAN, `.113` and `.114` can be assigned to two router interfaces. The remaining `.116–.255` is not a single subnet; find a new boundary according to the prefix for each later allocation.

## 3. Step-by-step Packet Tracer lab

Use the Office and Lab subnets above for this small lab. Take a router with two Ethernet interfaces, two switches and two PCs. Keep separate Layer 2 segments. Match G0/0 and G0/1 to the actual router model.

```text
PC-A .10/26 -- SW1 -- R1 G0/0 .1
                       R1 G0/1 .65 -- SW2 -- PC-B .70/27
```

| Device | Address / mask | Gateway |
| --- | --- | --- |
| PC-A | `192.168.10.10 / 255.255.255.192` | `192.168.10.1` |
| R1 G0/0 | `192.168.10.1 / 255.255.255.192` | — |
| R1 G0/1 | `192.168.10.65 / 255.255.255.224` | — |
| PC-B | `192.168.10.70 / 255.255.255.224` | `192.168.10.65` |

Configure PC addresses under Desktop → IP Configuration. In the router CLI:

```text
Router> enable
Router# configure terminal
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# ip address 192.168.10.1 255.255.255.192
Router(config-if)# no shutdown
Router(config-if)# exit
Router(config)# interface gigabitEthernet 0/1
Router(config-if)# ip address 192.168.10.65 255.255.255.224
Router(config-if)# no shutdown
Router(config-if)# end
Router# show ip interface brief
Router# show ip route
```

Expect both interfaces `up/up` and connected routes for `192.168.10.0/26` and `192.168.10.64/27` in the routing table. From PC-A run `ping 192.168.10.70`, and from PC-B run `ping 192.168.10.10`. The initial packet may time out during ARP. These two directly connected networks do not need static routes in this topology.

**If it fails:** Compare masks and gateways with the table, and check interface `no shutdown` and cable status. A router may reject overlapping interface subnets. Output can vary by simulator model and version.

## 4. Verify with the calculator

After calculating by hand, check using Python 3:

```text
python3 scripts/subnet_calculator.py --vlsm 192.168.10.0/24 --departments "Office:50,Lab:25,Management:10,WAN:2"
```

The calculator helps validate an IP plan; it does not configure routers or prove a Packet Tracer lab succeeded.

## Additional practice: VLSM plan for five subnets

From `172.16.4.0/24`, the total usable interface requirements are 100, 50, 20, 10 and 2 for a WAN. Each requirement includes its gateway interface; place each new subnet on **its own valid boundary**, not simply wherever the previous one ends. One possible largest-first plan:

| Purpose | Required | Network / prefix | Usable | Broadcast |
| --- | --- | --- | --- | --- |
| Office | 100 | `172.16.4.0/25` | `.1–.126` | `.127` |
| Lab | 50 | `172.16.4.128/26` | `.129–.190` | `.191` |
| Staff | 20 | `172.16.4.192/27` | `.193–.222` | `.223` |
| Management | 10 | `172.16.4.224/28` | `.225–.238` | `.239` |
| WAN | 2 | `172.16.4.240/30` | `.241–.242` | `.243` |

Possible gateways are Office `.1`, Lab `.129`, Staff `.193`, Management `.225`; WAN `.241` and `.242` can be the two router interfaces. These are examples, not the only valid choices. Independently check that every subnet is within the parent `/24`, none overlaps and each has sufficient capacity. `.244–.255` remains but is **not one specific CIDR subnet**. Do not assume all remaining addresses form a new `/28`: its boundary `.240` is already in use.

Compare the plan with the calculator in a terminal:

```text
python3 tools/subnet_calculator.py --vlsm 172.16.4.0/24 --departments "Office:100,Lab:50,Staff:20,Management:10,WAN:2"
```

If implementing this plan in a separate lab, verify each LAN's mask and gateway, the WAN `/30`, forward and return routes on both routers and ping in each direction. This calculation is not proof of a simulator run or routing.

## 5. Quiz

<details><summary>1. What conventional subnet is sufficient for 25 usable addresses?</summary>

A `/27` provides 30 usable addresses.
</details>
<details><summary>2. Which subnet contains 192.168.10.70 in the example?</summary>

`192.168.10.64/27`.
</details>
<details><summary>3. What is the broadcast for 192.168.10.96/28?</summary>

`192.168.10.111`.
</details>
<details><summary>4. Is a gateway in addition to usable host capacity?</summary>

No; the gateway interface consumes a usable address.
</details>
<details><summary>5. Why is allocating the largest subnet first useful?</summary>

It makes valid boundaries and sufficient contiguous space easier to find, reducing fragmentation.
</details>

[← Previous lesson](06-subnetting-basics.md) · [Course index](../README.md) · [Next lesson →](../03-cli-core-services/08-router-cli-basics.md)
