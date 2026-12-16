Language: [বাংলায় পড়ুন](../../../course/07-troubleshooting-practice/25-troubleshooting-methodology.md) | **English**

# 25. Network Troubleshooting Methodology

**Module:** 07 — Troubleshooting and Practice  
**Time:** About 120 minutes  
**Prerequisites:** [IPv4](../02-ipv4-subnetting/05-ipv4-addressing.md), [VLANs](../04-switching-l2-security/12-vlan-fundamentals.md), [Routing](../05-routing-redundancy-ipv6/17-static-default-routing.md)  
**Lab file:** Build the lab below; additional fault scripts are in [troubleshooting files](../../../pkt-files/troubleshooting/README.md).

## Learning objectives

- Follow a method from symptom through testing, cause, fix and retesting.
- Select PC, switch and router commands according to device role.
- Distinguish a bad gateway from a routing failure.
- Analyze common VLAN, DHCP, STP, OSPF, SSH and wireless symptoms.

## 1. Evidence, not guessing

First record **what fails, since when, who is affected and what still works**. Review the design and recent changes. Choose a possible cause and one safe test; use its result to narrow the cause and make an authorized small change. Finally rerun the original and related service tests and document the result and rollback.

```text
Symptom and scope -> current evidence -> possible cause -> one test
       -> authorized correction -> retest -> documentation / rollback
```

A bottom-up approach can check power/cable/port → VLAN → IP/mask/gateway → route → DNS/service. A failed ping alone does not prove a router or server is broken: a firewall can also block ICMP. Before changes, check scope and authorization and preserve the current configuration.

## 2. Which command runs where?

| Where | Command | What to inspect |
| --- | --- | --- |
| PC command prompt | `ipconfig` | IP, mask, gateway; `ipconfig /all` provides more where supported |
| PC or router | `ping <address>` | ICMP reachability to a destination; the first packet may time out during ARP |
| PC | `tracert <address>` | Clues about path hops; a filtered hop does not necessarily mean a down link |
| PC | `arp -a` | Local IPv4-to-MAC cache |
| Router / multilayer switch | `show ip interface brief` | IP and interface status/protocol |
| Router / multilayer switch | `show ip route` | Connected, static and learned routes |
| Switch | `show vlan brief`, `show interfaces trunk` | VLAN membership and trunk state/allowed VLANs |
| Switch | `show mac address-table dynamic` | Learned MACs, VLANs and ports |

`show running-config` helps explain configuration but can contain secrets and other sensitive information. Diagnostic commands and support differ by model, IOS and Packet Tracer version.

## 3. Lab: identify a wrong default gateway

Use a 1941 router, two switches and two PCs. Connect router G0/0 → SW1 → PC-A and router G0/1 → SW2 → PC-B. Match interface names to the model.

```text
PC-A .10 -- SW1 -- .1 G0/0 [R1] G0/1 .1 -- SW2 -- PC-B .10
   192.168.10.0/24                              192.168.20.0/24
```

| Device | IP / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| R1 G0/1 | `192.168.20.1 / 255.255.255.0` | — |
| PC-A | `192.168.10.10 / 255.255.255.0` | Initially wrong on purpose: `192.168.10.254` |
| PC-B | `192.168.20.10 / 255.255.255.0` | `192.168.20.1` |

### Router configuration

In an isolated lab, from router CLI user EXEC:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
no shutdown
exit
interface gigabitEthernet 0/1
ip address 192.168.20.1 255.255.255.0
no shutdown
end
show ip interface brief
show ip route
```

Set the PCs' addresses under **Desktop → IP Configuration** as in the table. `.254` is only a lab fault; do not put a gateway at that address. Expect both router interfaces `up/up` and both connected networks.

### Test and correct

1. On PC-A's command prompt use `ipconfig` and record its gateway; test the local router interface with `ping 192.168.10.1` and the remote PC with `ping 192.168.20.10`. The same-subnet `.1` ping can work, while remote ping should fail because of the wrong gateway. Retry if an initial packet times out during ARP.
2. Use `show ip route` on the router to confirm both connected subnets; no static route is required in this one-router topology. Check PC-B's gateway too.
3. Change PC-A's default gateway to `192.168.10.1`; leave other addresses unchanged. Ping PC-A ↔ PC-B in both directions again. Record `ipconfig`, route and ping results before and after.
4. If failure remains, inspect port status, masks, cables, duplicate IPs and ACL/policy. Do not record the lab as successful without running it.

## 4. Problem bank: tests from symptoms

| Symptom | Inspect first | Next action |
| --- | --- | --- |
| Wrong port in VLAN 20 | `show vlan brief`, port map | Assign the planned access VLAN to the correct port after assessing impact. |
| One-way static-routing ping | `show ip route` on both routers, PC gateways | Check forward and return routes and next hops. |
| ROAS inter-VLAN ping fails | `show interfaces trunk`, router interfaces/subinterfaces and gateways | Check allowed VLANs, dot1Q tags and parent `no shutdown`. |
| DHCP client has `169.254.x.x` | Link/VLAN, pool, `show ip dhcp binding` | Check DHCP reachability and relay if the server is remote. |
| Port is `err-disabled` | `show port-security interface ...`, logs and secure MACs | Correct the violation cause and perform authorized recovery. |
| New VLAN does not cross trunk | `show vlan brief` and `show interfaces trunk` on both switches | Check VLAN existence, allowed/forwarding lists and STP state. |
| OSPF neighbor table empty | `show ip ospf neighbor`, interfaces and area | Check IP/mask, network statements and whether transit is accidentally passive. |
| SSH login/key fails | `show ip ssh`, local users, VTY and reachability | Check hostname/domain, RSA support and `login local`/SSH policy. |
| Laptop wireless module will not fit | Power in Packet Tracer Physical tab | Power off the simulator laptop before inserting a compatible module. |

The [English troubleshooting bank](../../lessons/12-problem-solve.md) and [English CCNA troubleshooting guide](../../ccna-fundamentals/08-troubleshooting.md) retain additional commands and scenarios. The detailed Bengali originals remain available during migration too.

## Additional practice: an evidence-driven incident record

Use the wrong-gateway lab above and fill actual results only after your own tests. The following is a possible analysis, but you must supply **Observed** evidence:

| Step | Question / evidence | Record expected versus actual |
| --- | --- | --- |
| Scope | PC-A local gateway and PC-B remote destination; who is affected? | Source, destination, time and actual result |
| Physical / link | Cables, `show ip interface brief`, switch port | Interface states and model-specific output |
| Local addressing | PC-A `ipconfig`, local gateway ping | IP/mask/gateway and local ping results |
| Routes and return | R1 `show ip route`, PC-B gateway | Connected routes and reverse path |
| Hypothesis | PC-A's `.254` gateway may be wrong | Explain the different local and remote outcomes |
| Correction / rollback | Change only PC-A gateway to `.1`; record its prior value | Authorized change and results of the same retests |

One result does not prove another: a router interface can be up while a PC gateway is wrong; working gateway ping does not establish DNS or HTTP. Rather than changing everything on one failure, keep a baseline, then one hypothesis/test/change at a time. Remove secrets and personal information before sharing logs or running configuration. This is a worksheet, not a claim of a completed simulator test.

## 5. Quiz

<details><summary>1. What should you do first when remote ping fails?</summary>

Define the symptom and scope and collect evidence; do not change configuration without a cause.
</details>
<details><summary>2. Why might same-subnet ping work with a bad default gateway?</summary>

For a local destination, the host normally uses the destination MAC rather than the gateway.
</details>
<details><summary>3. Which command displays the routing table?</summary>

`show ip route` on the router.
</details>
<details><summary>4. What can `169.254.x.x` indicate?</summary>

Some clients use IPv4 link-local addressing when DHCP fails; the actual cause needs separate testing.
</details>
<details><summary>5. What should precede re-enabling an `err-disabled` port?</summary>

Identify and correct the violation cause and follow an authorized recovery plan.
</details>

[← Previous lesson](../06-security-mgmt-wireless-voip/24-voip-ip-telephony.md) · [Course index](../README.md) · [Next lesson →](26-practice-lab-guide.md)
