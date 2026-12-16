Language: [বাংলায় পড়ুন](../../../course/05-routing-redundancy-ipv6/18-dynamic-routing-ospf.md) | **English**

# 18. Dynamic Routing: RIPv2 and Single-Area OSPF

**Module:** 05 — Routing, Redundancy and IPv6  
**Time:** About 120 minutes  
**Prerequisites:** [Static and Default Routing](17-static-default-routing.md), [Subnetting](../02-ipv4-subnetting/06-subnetting-basics.md)  
**Lab file:** No new `.pkt` is supplied; build the topology yourself. The [original practical guide](../../../lessons/13-dynamic-routing-ospf.md) retains additional three-router redundant-topology and failover steps.

## Learning objectives

- Explain static versus dynamic routing and convergence.
- Understand basic differences between RIPv2 and OSPF.
- Configure RIPv2 and single-area OSPF separately on two routers.
- Verify neighbors, routing tables and bidirectional reachability.
- Understand the need for an alternate path when testing failover.

## 1. What is dynamic routing?

An administrator sets static routes. Dynamic routing protocols let routers exchange routing information with neighbors and calculate new paths after topology changes. **Convergence** is the process and time required for routers' tables to reach a stable state after a change. Dynamic routing does not automatically correct incorrect interfaces, addresses or policy.

**RIPv2** is a distance-vector protocol that uses hop count as its metric: the maximum usable metric is 15 and 16 means unreachable. **OSPFv2** is a link-state protocol that uses topology information for an area and considers path cost. This is OSPFv2 for IPv4, not OSPFv3 for IPv6. Both support CIDR/subnet masks; verify behavior against the model and IOS capabilities.

## 2. Common topology

Use two 1941 routers, two switches and two PCs. Connect PC-A → SW1 → R1 G0/0; R1 G0/1 → R2 G0/1; R2 G0/0 → SW2 → PC-B. Choose interfaces and Ethernet cables appropriate to your Packet Tracer models.

```text
PC-A .10 -- SW1 -- .1 [R1] .1 === .2 [R2] .1 -- SW2 -- PC-B .10
  192.168.10.0/24        10.0.0.0/30          192.168.20.0/24
```

| Device | Interface | IPv4 / mask | Gateway |
| --- | --- | --- | --- |
| PC-A | Fa0 | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| R1 | G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| R1 | G0/1 | `10.0.0.1 / 255.255.255.252` | — |
| R2 | G0/1 | `10.0.0.2 / 255.255.255.252` | — |
| R2 | G0/0 | `192.168.20.1 / 255.255.255.0` | — |
| PC-B | Fa0 | `192.168.20.10 / 255.255.255.0` | `192.168.20.1` |

Configure PC addresses from the table under **Desktop → IP Configuration**. Enter `no` if a router displays the initial dialog. The base configuration below is shared by both labs; use **separate simulator copies** for RIPv2 and OSPF. Do not add the previous lesson's static/default routes to this lab.

### R1: base configuration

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
end
```

### R2: base configuration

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
end
```

On both routers use `show ip interface brief` to verify interfaces are `up/up`; from R1 run `ping 10.0.0.2`. Correct PC gateways and cables before configuring a protocol.

## 3. Lab A: RIPv2

Use one copy of the base configuration. The PC-facing LAN is passive because it has no neighbor router: the LAN is advertised but RIP updates are not sent out that interface.

**R1:**

```text
configure terminal
router rip
version 2
no auto-summary
network 192.168.10.0
network 10.0.0.0
passive-interface gigabitEthernet 0/0
end
```

**R2:**

```text
configure terminal
router rip
version 2
no auto-summary
network 192.168.20.0
network 10.0.0.0
passive-interface gigabitEthernet 0/0
end
```

The IOS RIP `network` command enables matching interfaces; here `10.0.0.0` is the major network, while the WAN `/30` mask is configured separately on the interface. `no auto-summary` disables classful automatic summarization.

Run `show ip protocols` and `show ip route` on both routers. After convergence, expect R1 to show a RIP-learned `192.168.20.0/24` route and R2 to show `192.168.10.0/24`, commonly marked `R`. From PC-A run `ping 192.168.20.10`; from PC-B run `ping 192.168.10.10`. An initial packet may time out during ARP.

## 4. Lab B: single-area OSPFv2

Use a **new copy of the base topology**; do not retain Lab A RIP or previous static routes. An OSPF wildcard mask inverts the subnet-mask bits: `/24` mask `255.255.255.0` has wildcard `0.0.0.255`, and `/30` mask `255.255.255.252` has wildcard `0.0.0.3`. IOS OSPF `network` statements match interface addresses; they do not change interface subnet masks.

**R1:**

```text
configure terminal
router ospf 1
router-id 1.1.1.1
network 192.168.10.0 0.0.0.255 area 0
network 10.0.0.0 0.0.0.3 area 0
passive-interface gigabitEthernet 0/0
end
```

**R2:**

```text
configure terminal
router ospf 1
router-id 2.2.2.2
network 192.168.20.0 0.0.0.255 area 0
network 10.0.0.0 0.0.0.3 area 0
passive-interface gigabitEthernet 0/0
end
```

`1` is the local OSPF process ID; it does not have to match the other router's process ID. Keep router IDs unique. Both transit interfaces use `area 0`; a passive LAN interface can still advertise its subnet. Changing the router ID in a topology where OSPF is already running may require a process restart—do not restart real devices without authorization and impact assessment.

### Verify OSPF

On both routers in privileged EXEC:

```text
show ip interface brief
show ip ospf neighbor
show ip ospf interface brief
show ip route
show ip protocols
```

Expect the transit interfaces up and the two-router neighbor state `FULL`. R1 should normally show remote `192.168.20.0/24` and R2 `192.168.10.0/24` as `O` routes. Ping between both PCs in both directions. Exact output and convergence times vary by model/version.

### Alternate paths and failover

The two-router topology above has only one transit link: if it fails there is no alternate path. Dynamic routing does not create a spare link by itself. In the [original three-router lab](../../../lessons/13-dynamic-routing-ospf.md), configure addressing and OSPF adjacencies on its redundant topology, inspect routes on all three routers, then disable one link and recheck routes and ping after convergence. Do not claim failover succeeded until you test it in the simulator.

## Extended lab: three-router redundant triangle

This is a **separate project** from the two-router lab above. Use three 2911 routers (three Gigabit ports each), three switches and three PCs to build the [original redundant scenario](../../lessons/13-dynamic-routing-ospf.md). The three router-to-router links use separate cables; check model, ports and cable type. No ready-made `.pkt` is claimed.

```text
                         R3 -- SW3 -- PC3 192.168.3.10/24
                        /  \
           10.0.23.0/30    10.0.13.0/30
                      /      \
 PC2 -- SW2 -- R2 ======== R1 -- SW1 -- PC1
 192.168.2.10  10.0.12.0/30          192.168.1.10
```

| Router | G0/0 LAN / gateway | G0/1 | G0/2 |
| --- | --- | --- | --- |
| R1 | `192.168.1.1/24` | `10.0.12.1/30` → R2 G0/1 | `10.0.13.1/30` → R3 G0/2 |
| R2 | `192.168.2.1/24` | `10.0.12.2/30` → R1 G0/1 | `10.0.23.1/30` → R3 G0/1 |
| R3 | `192.168.3.1/24` | `10.0.23.2/30` → R2 G0/2 | `10.0.13.2/30` → R1 G0/2 |

PC1/PC2/PC3 use `192.168.1.10/24`, `192.168.2.10/24`, `192.168.3.10/24` respectively; each gateway is its local router's LAN `.1`. Use **Desktop → IP Configuration → Static** on PCs. Run each block **only on the named router**; all three protocol configurations use area 0 and passive LAN interfaces.

**R1:**

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.1.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 10.0.12.1 255.255.255.252
 no shutdown
 exit
interface gigabitEthernet 0/2
 ip address 10.0.13.1 255.255.255.252
 no shutdown
 exit
router ospf 1
 router-id 1.1.1.1
 passive-interface gigabitEthernet 0/0
 network 192.168.1.0 0.0.0.255 area 0
 network 10.0.12.0 0.0.0.3 area 0
 network 10.0.13.0 0.0.0.3 area 0
end
```

**R2:**

```text
enable
configure terminal
hostname R2
interface gigabitEthernet 0/0
 ip address 192.168.2.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 10.0.12.2 255.255.255.252
 no shutdown
 exit
interface gigabitEthernet 0/2
 ip address 10.0.23.1 255.255.255.252
 no shutdown
 exit
router ospf 1
 router-id 2.2.2.2
 passive-interface gigabitEthernet 0/0
 network 192.168.2.0 0.0.0.255 area 0
 network 10.0.12.0 0.0.0.3 area 0
 network 10.0.23.0 0.0.0.3 area 0
end
```

**R3:**

```text
enable
configure terminal
hostname R3
interface gigabitEthernet 0/0
 ip address 192.168.3.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 10.0.23.2 255.255.255.252
 no shutdown
 exit
interface gigabitEthernet 0/2
 ip address 10.0.13.2 255.255.255.252
 no shutdown
 exit
router ospf 1
 router-id 3.3.3.3
 passive-interface gigabitEthernet 0/0
 network 192.168.3.0 0.0.0.255 area 0
 network 10.0.23.0 0.0.0.3 area 0
 network 10.0.13.0 0.0.0.3 area 0
end
```

`0.0.0.255` is the wildcard for `/24`, `0.0.0.3` for `/30`. An OSPF network statement matches interfaces for process participation; the passive LAN is advertised but sends no neighbor hellos. In a fresh lab set unique router IDs at process startup; changing an active process ID may require a restart, considered only in an authorized lab.

On each router inspect `show ip interface brief`, `show ip ospf neighbor` and `show ip route`. Expect FULL adjacency with the neighbor on each point-to-point Ethernet segment and `O` routes to remote LANs; verify PC1 ↔ PC2 and PC1 ↔ PC3 ping in both directions. Wait for OSPF convergence and retry initial ARP timeouts. Check that other static routes are not masking this test.

**Failover test:** only on a saved copy of this isolated project, disconnect the R1–R2 link. After convergence inspect neighbor and route tables again on R1 and R2 and repeat PC1 ↔ PC2 ping; expect the alternate R1 → R3 → R2 path. Restore the link and retest state and ping. Record actual next hops, interfaces and times before and after; a diagram alone is not route-table evidence. If neighbors do not form, inspect WAN up/up, `/30` on both ends, area, router IDs, passive status and hello/timers/model support. Use a separate copy for RIP on the same topology; do not mix RIP and OSPF and confuse protocol results. This lab has not been run here in Packet Tracer.

## 5. Troubleshooting

- **No neighbor:** Check interface up/up, IP/mask on the same link, OSPF network statements, area and whether the transit interface is accidentally passive.
- **Neighbor exists but route does not:** Check the remote LAN interface is up, matching network statements, `show ip protocols` and `show ip route`.
- **PC ping fails:** Check both PCs' addresses/masks/gateways, routes in both directions and ACL policy if present.
- **Wrong protocol's route appears:** Check whether RIP, OSPF and static routes were mixed instead of using separate lab copies.
- To persist configuration after testing, run `copy running-config startup-config` on the relevant routers; obtain authorization for production changes.

## 6. Quiz

<details><summary>1. What is convergence?</summary>

The process and time for routing information to reach a new stable state after a topology change.
</details>
<details><summary>2. What metric does RIPv2 use?</summary>

Hop count; 16 means unreachable.
</details>
<details><summary>3. What is the wildcard mask for /30?</summary>

`0.0.0.3`.
</details>
<details><summary>4. Which command displays OSPF neighbors?</summary>

`show ip ospf neighbor`.
</details>
<details><summary>5. If the only transit link fails, will OSPF create a new path in this two-router lab?</summary>

No; without an alternate physical/logical path there is no alternative route to select.
</details>

[← Previous lesson](17-static-default-routing.md) · [Course index](../README.md) · [Next lesson →](19-hsrp-gateway-redundancy.md)
