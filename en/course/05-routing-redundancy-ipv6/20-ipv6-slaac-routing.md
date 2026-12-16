Language: [বাংলায় পড়ুন](../../../course/05-routing-redundancy-ipv6/20-ipv6-slaac-routing.md) | **English**

# 20. IPv6, SLAAC and Routing

**Module:** 05 — Routing, Redundancy and IPv6  
**Time:** About 120 minutes  
**Prerequisites:** [Static Routing](17-static-default-routing.md), [OSPF](18-dynamic-routing-ospf.md)  
**Lab file:** No new `.pkt` is supplied; build the topology below. The [original English IPv6 guide](../../lessons/18-ipv6-slaac-routing.md) has a broader three-router scenario.

## Learning objectives

- Identify IPv6 addresses, prefixes and link-local addresses.
- Understand Router Advertisements, SLAAC and Neighbor Discovery.
- Configure IPv6 forwarding and static routes.
- Configure and verify single-area OSPFv3 in a separate topology copy.
- Check client addresses and routes in both directions independently.

## 1. IPv6 foundations

An IPv6 address is 128 bits, written in eight hexadecimal groups. Leading zeros can be omitted; one consecutive sequence of zero groups may be abbreviated with `::` once per address. For example, `2001:0db8:0010:0000:0000:0000:0000:0001` → `2001:db8:10::1`. A `/64` prefix identifies the first 64 bits as the network portion. `2001:db8::/32` is a documentation range; the addresses in this lab are not public internet services.

**Link-local** addresses normally come from `fe80::/10` and operate on the local link. IPv6 has no broadcast; it uses multicast and Neighbor Discovery. Instead of IPv4 ARP, Neighbor Discovery helps determine a local neighbor's link-layer address. DAD can be used to detect duplicate addresses.

With **SLAAC**, a host can form an address using an appropriate prefix from a router's **Router Advertisement (RA)**. The host normally uses the RA-sending router's link-local address as its default router. Obtaining a SLAAC address does not guarantee remote-subnet routing or DNS works; how DNS is obtained varies with client and network configuration.

## 2. Lab topology and base configuration

Use two 1941 routers, two switches and two PCs. Connect PC-A → SW1 → R1 G0/0; R1 G0/1 → R2 G0/1; R2 G0/0 → SW2 → PC-B. Choose Ethernet cables and interface names appropriate for the device models.

```text
PC-A -- SW1 -- [R1] G0/1 ===== G0/1 [R2] -- SW2 -- PC-B
 2001:db8:10::/64    2001:db8:12::/64     2001:db8:20::/64
```

| Interface | IPv6 address / prefix | Role |
| --- | --- | --- |
| R1 G0/0 | `2001:db8:10::1/64` | PC-A LAN and RA |
| R1 G0/1 | `2001:db8:12::1/64` | Transit |
| R2 G0/1 | `2001:db8:12::2/64` | Transit |
| R2 G0/0 | `2001:db8:20::1/64` | PC-B LAN and RA |
| PC-A / PC-B | SLAAC from the respective LAN `/64` | Default router from RA |

### R1 base configuration

Enter `no` if the router displays the initial dialog. From R1 user EXEC:

```text
enable
configure terminal
hostname R1
ipv6 unicast-routing
interface gigabitEthernet 0/0
ipv6 address 2001:db8:10::1/64
no shutdown
exit
interface gigabitEthernet 0/1
ipv6 address 2001:db8:12::1/64
no shutdown
end
```

### R2 base configuration

```text
enable
configure terminal
hostname R2
ipv6 unicast-routing
interface gigabitEthernet 0/0
ipv6 address 2001:db8:20::1/64
no shutdown
exit
interface gigabitEthernet 0/1
ipv6 address 2001:db8:12::2/64
no shutdown
end
```

`ipv6 unicast-routing` enables IPv6 forwarding on the router; check RA and host autoconfiguration support for your model/version. On each PC, select IPv6 **Auto Config** or the equivalent under **Desktop → IP Configuration**. Inspect the GUI or supported `ipconfig` output to check each PC received an IPv6 address from its LAN prefix and a default router. The full auto-generated address varies by lab; record it.

On routers, run `show ipv6 interface brief` to inspect LAN and transit interface state. From R1 test `ping 2001:db8:12::2`. A PC receiving an address and a working transit link are **separate checks**.

## 3. Lab A: IPv6 static routes

Use one copy of the base topology. From privileged EXEC on R1 and R2 respectively:

**R1:**

```text
configure terminal
ipv6 route 2001:db8:20::/64 2001:db8:12::2
end
show ipv6 route
```

**R2:**

```text
configure terminal
ipv6 route 2001:db8:10::/64 2001:db8:12::1
end
show ipv6 route
```

Inspect local connected networks and the remote `/64` static route in both routing tables. Ping PC-B's **actual SLAAC address** from PC-A, and PC-A's actual address from PC-B. Initial neighbor discovery may cause a temporary timeout. Do not assume bidirectional ping succeeds without a return route.

## 4. Lab B: single-area OSPFv3

Use a **new copy of the base topology** without Lab A's IPv6 static routes. Check device/IOS support for the interface-level syntax below. An OSPFv3 router ID is still a 32-bit dotted-decimal identifier; it does not instruct you to configure an IPv4 address on an interface. Keep each router ID unique.

**R1:**

```text
configure terminal
ipv6 router ospf 1
router-id 1.1.1.1
exit
interface gigabitEthernet 0/0
ipv6 ospf 1 area 0
exit
interface gigabitEthernet 0/1
ipv6 ospf 1 area 0
end
```

**R2:**

```text
configure terminal
ipv6 router ospf 1
router-id 2.2.2.2
exit
interface gigabitEthernet 0/0
ipv6 ospf 1 area 0
exit
interface gigabitEthernet 0/1
ipv6 ospf 1 area 0
end
```

Both transit interfaces are enabled in area 0 to form a neighbor relationship. There is no other router on each LAN; if supported, passive-interface configuration can limit hellos there. Obtain authorization and assess impact before changing protocols in production.

### Verification

On both routers in privileged EXEC:

```text
show ipv6 interface brief
show ipv6 ospf neighbor
show ipv6 route
```

Expect the transit link up and OSPFv3 neighbor state `FULL`. Look for an OSPF-learned route to remote `2001:db8:20::/64` on R1 and `2001:db8:10::/64` on R2. Then ping in both directions using the PCs' recorded full SLAAC addresses. Output, convergence and command support vary by simulator/model/version; do not claim success without running the test.

## Alternative lab: explicit link-local gateways and a static PC

The original [IPv6 scenario](../../lessons/18-ipv6-slaac-routing.md) uses SLAAC for PC0 but a static PC1, making a fixed test destination easy to repeat. Save a **separate copy of the base topology** above; R1/R2 global addresses and `ipv6 unicast-routing` are already configured. Make these changes only in an isolated lab.

```text
PC0 SLAAC -- R1 LAN fe80::1 -- 2001:db8:12::/64 -- R2 LAN fe80::2 -- PC1 static
 2001:db8:10::/64                                               2001:db8:20::10/64
```

On the **R1 LAN interface** and **R2 LAN interface**, respectively:

```text
! R1 only
configure terminal
interface gigabitEthernet 0/0
 ipv6 address fe80::1 link-local
end
show ipv6 interface brief
```

```text
! R2 only
configure terminal
interface gigabitEthernet 0/0
 ipv6 address fe80::2 link-local
end
show ipv6 interface brief
```

Select **Desktop → IP Configuration → IPv6 Auto Config** on PC0; verify its actual global address and RA-provided `fe80::1` gateway in `ipconfig` or the GUI. Set PC1 IPv6 Static: address `2001:db8:20::10`, prefix length `64`, gateway `fe80::2`. RA can take time; GUI and output differ by model/version. A link-local gateway is for its local link; do not use `fe80::2` as a remote host address. SLAAC does not guarantee DNS delivery in this example.

### First static, then OSPFv3 on the same copy

For the static stage apply the **Lab A** routes above on both routers. Expect `S 2001:db8:20::/64` on R1 and `S 2001:db8:10::/64` on R2 in `show ipv6 route`. From PC0 run `ping 2001:db8:20::10`; from PC1 run `ping <PC0's actual global IPv6>`. The first packet can time out during Neighbor Discovery.

To observe OSPFv3 separately on the same copy, remove **only these lab routes**; on R1:

```text
configure terminal
no ipv6 route 2001:db8:20::/64 2001:db8:12::2
end
show ipv6 route
```

On R2:

```text
configure terminal
no ipv6 route 2001:db8:10::/64 2001:db8:12::1
end
show ipv6 route
```

Then apply **Lab B** process 1 and interface-level `ipv6 ospf 1 area 0` above to each correct router. On both routers inspect `show ipv6 ospf neighbor` and `show ipv6 route`; expect the transit neighbor FULL and remote prefixes marked `O`. Repeat PC ping in both directions. If static routes remain, their lower administrative distance can leave `S` in the table even when OSPF adjacency exists. Use `show ipv6 route ospf` if the model supports it; otherwise inspect the complete `show ipv6 route`. Record unsupported OSPFv3 commands or failed auto-configuration as limitations, not successes. To save, run `copy running-config startup-config` on both routers. This lab has not been run here in Packet Tracer.

## 5. Troubleshooting

- **PC gets no address:** Check the LAN link, router `ipv6 unicast-routing`, interface IPv6 address and RA/Auto Config support.
- **Address exists but remote ping fails:** Check the client default router, routes on both routers, transit link and IPv6 forwarding.
- **No OSPFv3 neighbor:** Check transit interfaces are up, correct `ipv6 ospf 1 area 0` at both ends, unique router IDs and protocol support.
- **Wrong route source:** Check static and OSPF labs were not mixed in the same copy. To retain configuration after testing, you can run `copy running-config startup-config` on the devices.
- This topology has one transit link; OSPF does not create an alternate physical path on its own.

## 6. Quiz

<details><summary>1. How many bits are in an IPv6 address?</summary>

128 bits.
</details>
<details><summary>2. Does IPv6 use ARP?</summary>

No; it uses Neighbor Discovery to identify local neighbors.
</details>
<details><summary>3. Does obtaining a SLAAC address guarantee remote routing?</summary>

No; default router, forward and return routes require separate checks.
</details>
<details><summary>4. Which command displays IPv6 OSPF neighbors?</summary>

`show ipv6 ospf neighbor`.
</details>
<details><summary>5. Is `2001:db8::/32` a real public internet service in this lab?</summary>

No; it is an example documentation prefix.
</details>

[← Previous lesson](19-hsrp-gateway-redundancy.md) · [Course index](../README.md) · [Next lesson →](../06-security-mgmt-wireless-voip/21-acl-nat.md)
