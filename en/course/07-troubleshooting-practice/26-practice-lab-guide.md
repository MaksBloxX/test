Language: [বাংলায় পড়ুন](../../../course/07-troubleshooting-practice/26-practice-lab-guide.md) | **English**

# 26. Practice Lab Guide

**Module:** 07 — Troubleshooting and Practice  
**Time:** Self-paced; the guided starter takes about 30 minutes  
**Prerequisites:** [Troubleshooting Methodology](25-troubleshooting-methodology.md) and lessons for each topic  
**Lab file:** Build and save a `.pkt` for each task; no complete ready-made `.pkt` is claimed for this list.

## Learning objectives

- Make topology, address and port plans from requirements.
- Attempt guided labs before opening solutions.
- Apply the same method to harder and independent tasks.
- Record results using `show`, `ping` and service tests.

## 1. Practice workflow

For each task, write requirements and expected traffic first. Then make a port/IP table, configure, verify and troubleshoot. Save a separate Packet Tracer file. Never record an expected result as an actual result without running the simulator.

```text
Requirements -> Diagram + IP/port plan -> Build -> Test -> Fix -> Record
                       |                                  |
                       `-- consult the lesson if needed ---'
```

## 2. Guided starter: LAN and gateway

**Goal:** Build a LAN with one router, one switch and two PCs; ping PC0 ↔ PC1 and PC → gateway.

| Device | Address / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.1.1 / 255.255.255.0` | — |
| PC0 | `192.168.1.2 / 255.255.255.0` | `192.168.1.1` |
| PC1 | `192.168.1.3 / 255.255.255.0` | `192.168.1.1` |

Connect PC0 and PC1 to switch access ports and R1 G0/0 to another switch port. Match interfaces and cables to your model and set the table's values under each PC's **Desktop → IP Configuration**. Configure the router yourself first; open the solution if needed.

<details><summary>Show router solution</summary>

From router CLI user EXEC:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.1.1 255.255.255.0
no shutdown
end
copy running-config startup-config
```

Accept the default filename at the save prompt.
</details>

Use `show ip interface brief` on the router to check G0/0 `up/up`; from PC0 test `ping 192.168.1.1` and `ping 192.168.1.3`. Retry if the first packet times out during ARP. Same-subnet PC0 → PC1 communication does not require the router; gateway ping checks the router interface separately. If needed, inspect cables, masks, duplicate IPs, switch ports and router `no shutdown`.

## 3. Guided practice: 10 steps

The first six are basic, the last four integrated. Record your own address/port plan and verification evidence for each.

| # | Task | Verify |
| --- | --- | --- |
| 1 | Basic LAN and ping: starter lab above. | Interface up, PC ↔ PC and gateway ping. |
| 2 | Two routers and separate LANs with static and return routes. | `show ip route` on both, ping both directions. |
| 3 | Router DHCP pool, exclusions and two clients. | `show ip dhcp binding`, client IP/mask/gateway. |
| 4 | Create two VLANs and assign access ports. | `show vlan brief`; same VLAN works, different VLANs do not without routing. |
| 5 | DNS A record and HTTP page on a server. | Test server IP and name separately. |
| 6 | VLAN trunk between two switches. | `show interfaces trunk` on both ends, end-to-end same-VLAN ping. |
| 7 | Router-on-a-stick gateways for two VLANs. | Subinterface/tags, gateways and inter-VLAN ping. |
| 8 | Access port security and lab-only violation. | Secure MAC, violation counter and authorized recovery. |
| 9 | LACP EtherChannel and STP root test. | `show etherchannel summary`, `show spanning-tree`; state after link failure. |
| 10 | Mini office combining VLANs, routing, DHCP and server. | Test every VLAN, gateway, lease and service. |

Use the relevant course labs first. The earlier [English guided companion](../../lessons/10-practice-lab.md) is an adaptation; the complete original Bengali IP tables, hints and solutions remain linked there during migration.

## 4. Independent practice: 20 tasks

Make your own plan and tests before looking at solutions. These are the core requirements; the [English practice companion](../../lessons/11-practice-list.md) links to the detailed Bengali original. Create faults and loops only in isolated labs.

### Basic

1. Build a `10.0.0.0/8` LAN with router, switch and two PCs; PC-to-PC ping.
2. Set router hostname `LAB-R1`, G0/0 `172.16.0.1/16`; save and verify.
3. Two routers: WAN `192.168.100.0/30`, LANs `172.16.1.0/24` and `172.16.2.0/24`; static routes and return ping.
4. DHCP pool `TEST` on `200.20.20.0/24`; exclude `.1–.20` and verify leases. This is an isolated lab address plan, not a real public network.
5. VLAN 30 `BAN`, VLAN 40 `ENG`, two PCs per VLAN; verify same-VLAN connectivity and cross-VLAN isolation.
6. Record relevant interface, route, VLAN and configuration information using `show` commands.
7. Apply port security on Fa0/1 for one PC; test a lab-only violation and safe recovery.

### Intermediate

8. Trunk two switches; put PCs in the same VLAN at both ends; verify trunk and ping.
9. Router-on-a-stick for VLAN 50 `192.168.50.0/24` and VLAN 60 `192.168.60.0/24`; ping both ways and record observed TTL.
10. DNS/HTTP server `192.168.50.100` and name `www.lab.local`; compare client behavior with and without DNS.
11. Create an isolated loop between three switches; inspect STP state, then attempt to elect the third as root and compare.
12. Build a two-link LACP EtherChannel between two switches; check bundle status, disconnect one link and test ping.
13. Add a DNS option to router DHCP; verify client IP and DNS settings.

### Integrated and exam practice

14. Use inter-VLAN and static routing across two VLANs and two routers; draw the complete addressing and return-path plan first.
15. Obtain a client lease from a DHCP server on another subnet; check whether relay is needed at the client-facing gateway.
16. Design an office with two departments, two PCs each, a static-IP printer and web server; test access from each department.
17. Create and identify three separate faults one at a time: interface shutdown, wrong gateway and missing return route.
18. Build two VLANs, inter-VLAN routing, DHCP, DNS and HTTP in 45 minutes; record time and outcomes.
19. Add VLAN 70 to task 18 and test the existing services from the new VLAN.
20. Review the saved configuration later and explain each important command; repeat the lab if unclear.

## 5. Practice scorecard

For each task record topology and filename; IP/port plan; start/end time; expected and actual `show`/ping/service results; fault, cause and correction. Even if ping passes, test DNS, HTTP or port-security violations separately.

## 6. Quiz

<details><summary>1. What should be written before configuration?</summary>

Requirements, topology and an IP/port plan.
</details>
<details><summary>2. Is a router always needed for same-subnet ping?</summary>

No, not with working local Layer 2 and correct addressing.
</details>
<details><summary>3. Which command shows DHCP leases?</summary>

`show ip dhcp binding` on the DHCP router; switch snooping bindings are separate.
</details>
<details><summary>4. Why check return routes for static routing?</summary>

Communication fails if the request arrives but the reply has no path back.
</details>
<details><summary>5. Does successful ping prove HTTP works?</summary>

No; verify the HTTP service and browser test separately.
</details>

[← Previous lesson](25-troubleshooting-methodology.md) · [Course index](../README.md) · [Next lesson →](27-broken-labs-challenge.md)
