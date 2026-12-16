Language: [বাংলায় পড়ুন](../../../course/05-routing-redundancy-ipv6/17-static-default-routing.md) | **English**

# 17. Static and Default Routing

**Module:** 05 — Routing, Redundancy and IPv6  
**Time:** About 90 minutes  
**Prerequisites:** [IPv4 Addressing](../02-ipv4-subnetting/05-ipv4-addressing.md), [Router CLI](../03-cli-core-services/08-router-cli-basics.md)  
**Lab file:** [Static routing `.pkt`](../../../labs/pkt/labs/lesson-02-static-routing.pkt); its ports/IPs may differ from the lab below.

## Learning objectives

- Explain connected, static and default routes.
- Understand next hops and longest-prefix match.
- Configure forward and return routes on two routers.
- Verify routing tables, interfaces and end-to-end ping.

## 1. How does a router choose a path?

A router looks at a packet's destination IP and selects a suitable route from its routing table. When an interface has a valid IP and active link, its network normally appears as a **connected route**. An administrator configures a **static route** with a destination prefix and next hop. With dynamic routing, routers can learn paths through a protocol; that is covered in the next lesson.

When multiple routes match, the most specific prefix is generally used: **longest-prefix match**. `0.0.0.0/0` is the IPv4 default route, used if no more-specific route matches. A default route alone does not guarantee internet connectivity; onward and return paths and any required policy/NAT must also be correct.

```text
Destination 192.168.20.10
      |
      +-- Does 192.168.20.0/24 match? --> yes: more-specific route
      `-- Otherwise, if 0.0.0.0/0 exists --> default next hop
```

A next-hop IP is the reachable interface of the next router, not the final host. A route in one direction is not enough; the response needs a return path too.

## 2. Lab topology and address plan

Use two Cisco 1941 routers, two switches and two PCs. Connect each router's G0/0 to its LAN switch and G0/1 to the other router's G0/1. Match Ethernet cable selection and interface names to your Packet Tracer models.

```text
PC-A .10 -- SW1 -- .1 G0/0 [R1] G0/1 .1 === .2 G0/1 [R2] G0/0 .1 -- SW2 -- PC-B .10
     192.168.10.0/24                  10.0.0.0/30                   192.168.20.0/24
```

| Device | Interface | Address / mask | Gateway |
| --- | --- | --- | --- |
| PC-A | FastEthernet0 | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| R1 | G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| R1 | G0/1 | `10.0.0.1 / 255.255.255.252` | — |
| R2 | G0/1 | `10.0.0.2 / 255.255.255.252` | — |
| R2 | G0/0 | `192.168.20.1 / 255.255.255.0` | — |
| PC-B | FastEthernet0 | `192.168.20.10 / 255.255.255.0` | `192.168.20.1` |

The conventional usable addresses in `10.0.0.0/30` are `.1` and `.2`. In this lab, configure a specific static route to R2's LAN on R1 and a default route toward R1 on R2. This is only a routing example; R1 has no onward path for unknown destinations.

## 3. Configure R1 and R2

On both PCs set address, mask and gateway from the table under **Desktop → IP Configuration**. Enter `no` if a router CLI presents the initial dialog. From R1 user EXEC:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
no shutdown
exit
interface gigabitEthernet 0/1
ip address 10.0.0.1 255.255.255.252
no shutdown
exit
ip route 192.168.20.0 255.255.255.0 10.0.0.2
end
copy running-config startup-config
```

From R2 user EXEC:

```text
enable
configure terminal
hostname R2
interface gigabitEthernet 0/0
ip address 192.168.20.1 255.255.255.0
no shutdown
exit
interface gigabitEthernet 0/1
ip address 10.0.0.2 255.255.255.252
no shutdown
exit
ip route 0.0.0.0 0.0.0.0 10.0.0.1
end
copy running-config startup-config
```

Accept the default filename if prompted when saving. In `ip route`, the first address is the destination network, the second is the mask, and the last is the next-hop IP. R1's static route is only for `192.168.20.0/24`; R2's default sends destinations with no more-specific match toward R1. On real networks, understand default-route effects and possible loops and obtain authorization before changing configuration.

## 4. Verification and packet flow

On each router in privileged EXEC:

```text
show ip interface brief
show ip route
show running-config
```

Check both interfaces are `up/up` and directly connected networks appear. On R1 check the static route for `192.168.20.0/24`; on R2 check the default route via `10.0.0.1`. IOS output commonly marks static routes `S` and default routes `S*`; exact output varies by model/version.

From R1 run `ping 10.0.0.2`; from PC-A run `ping 192.168.10.1`, `ping 10.0.0.2` and `ping 192.168.20.10`. Also run `ping 192.168.10.10` from PC-B. An initial packet may time out during ARP; retry.

PC-A recognizes a remote destination and sends to gateway R1. R1's static route uses R2 as next hop; R2 delivers to PC-B on its connected LAN. PC-B's reply returns through its R2 gateway; R2's default route sends it to R1, which forwards it to its connected LAN.

## 5. Troubleshooting

- **Interface down:** Check ports/cables, the other endpoint and `no shutdown`.
- **Router-to-router ping fails:** Check both G0/1 addresses, `/30` masks and link state.
- **Router ping works but end-to-end fails:** Check PC IP/mask/gateway, R1's destination route and R2's return/default route.
- **Route missing:** Check the command in the correct mode, next-hop reachability and interface state; output varies by model/version.
- **Specific/default route points the wrong way:** Use `show ip route` to inspect the most-specific matching prefix and next hop. Verify results yourself in the simulator.

## Alternative original lab plan: specific static routes in both directions

The preceding lab used a default route on R2 for return traffic. Now use the separate address plan from the original [two-router scenario](../../lessons/02-static-routing.md) and configure specific routes in both directions. Create a separate `.pkt` or clear the prior configuration first; do not run both plans together. If opening the [retained lab file](../../../labs/pkt/labs/lesson-02-static-routing.pkt), inspect its interfaces and configuration first.

```text
PC0 -- SW1 -- R1 G0/0       R1 G0/1 ----- R2 G0/1       R2 G0/0 -- SW2 -- PC1
 .1.10         .1.1                 10.0.0.1/30   10.0.0.2/30         .2.1        .2.10
       192.168.1.0/24                                          192.168.2.0/24
```

| Device / port | IP / mask | Gateway |
| --- | --- | --- |
| PC0 | `192.168.1.10 / 255.255.255.0` | `192.168.1.1` |
| R1 G0/0 | `192.168.1.1 / 255.255.255.0` | — |
| R1 G0/1 | `10.0.0.1 / 255.255.255.252` | — |
| R2 G0/1 | `10.0.0.2 / 255.255.255.252` | — |
| R2 G0/0 | `192.168.2.1 / 255.255.255.0` | — |
| PC1 | `192.168.2.10 / 255.255.255.0` | `192.168.2.1` |

Connect PC0 Fa0 → SW1 Fa0/1, SW1 G0/1 → R1 G0/0, R1 G0/1 → R2 G0/1, R2 G0/0 → SW2 G0/1 and SW2 Fa0/1 → PC1 Fa0. Use straight-through for PC/switch/router links and crossover for direct router–router Ethernet; other cables may work on models supporting auto-MDIX. Match interface names to your model. Set the table values on each PC via **Desktop → IP Configuration → Static**.

**R1 CLI:**

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.1.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 10.0.0.1 255.255.255.252
 no shutdown
 exit
ip route 192.168.2.0 255.255.255.0 10.0.0.2
end
copy running-config startup-config
show ip interface brief
show ip route
```

**R2 CLI:**

```text
enable
configure terminal
hostname R2
interface gigabitEthernet 0/0
 ip address 192.168.2.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 10.0.0.2 255.255.255.252
 no shutdown
 exit
ip route 192.168.1.0 255.255.255.0 10.0.0.1
end
copy running-config startup-config
show ip interface brief
show ip route
```

Accept the default filename at each save prompt. Expect `S 192.168.2.0/24` via `10.0.0.2` on R1 and `S 192.168.1.0/24` via `10.0.0.1` on R2; also inspect connected LAN and WAN routes. From R1 run `ping 10.0.0.2`, from PC0 run `ping 192.168.1.1`, `ping 10.0.0.2`, `ping 192.168.2.10`, and from PC1 run `ping 192.168.1.10`. Retry an initial ARP timeout. These are expectations, not observed results until you run the simulator.

**Return-path test:** only on a saved copy in an isolated lab, issue `no ip route 192.168.1.0 255.255.255.0 10.0.0.1` on R2. Retest ping from PC0 to PC1; the request can reach R2's LAN, but ping fails if the reply lacks a return route. Collect evidence with `show ip route` and `show running-config`, then restore `ip route 192.168.1.0 255.255.255.0 10.0.0.1` on R2 and ping both directions. An existing default or more-specific return route could also carry traffic, so inspect the route table before the fault test. Compare this recovery with [broken-lab case 01](../07-troubleshooting-practice/27-broken-labs-challenge.md).

## 6. Quiz

<details><summary>1. Who determines a static route?</summary>

An administrator configures the destination prefix and next hop or suitable exit interface.
</details>
<details><summary>2. What is the IPv4 default-route prefix?</summary>

`0.0.0.0/0`.
</details>
<details><summary>3. If /24 and /0 both match a destination, which is more specific?</summary>

`/24`; it is more specific than `/0` under longest-prefix matching.
</details>
<details><summary>4. Why are routes in both directions important?</summary>

Even if the request arrives, end-to-end communication fails without a suitable reply path.
</details>
<details><summary>5. Does a default route guarantee internet access?</summary>

No; onward and return paths and any required policy/NAT must also be correct.
</details>

[← Previous lesson](../04-switching-l2-security/16-dhcp-snooping-dai.md) · [Course index](../README.md) · [Next lesson →](18-dynamic-routing-ospf.md)
