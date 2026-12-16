Language: [বাংলায় পড়ুন](../../../course/05-routing-redundancy-ipv6/19-hsrp-gateway-redundancy.md) | **English**

# 19. HSRP: Gateway Redundancy

**Module:** 05 — Routing, Redundancy and IPv6  
**Time:** About 90 minutes  
**Prerequisites:** [Static Routing](17-static-default-routing.md), [VLANs and Layer 2](../04-switching-l2-security/12-vlan-fundamentals.md)  
**Lab file:** No new `.pkt` is supplied; build the topology below. The [existing English HSRP guide](../../lessons/17-hsrp-gateway-redundancy.md) covers an additional upstream and return-route scenario.

## Learning objectives

- Explain a default-gateway single point of failure and an HSRP virtual IP.
- Understand active/standby roles, priority and preempt.
- Configure the same HSRP group on two routers.
- Test gateway failover and recovery yourself.
- Distinguish gateway failover from upstream routing.

## 1. What is HSRP?

A host normally uses one default gateway. If that gateway router fails, the host may lose access to other networks. **Hot Standby Router Protocol (HSRP)** lets multiple routers on the same LAN form a gateway group with a **virtual IP (VIP)** and virtual MAC. Hosts use the VIP as their gateway, not one router's physical IP.

```text
                         R1 G0/0: 192.168.50.2/24 (priority 120)
                        /
PC0 -- SW1 (VLAN 10) --+-- virtual gateway: 192.168.50.1
                        \
                         R2 G0/0: 192.168.50.3/24 (priority 100)
```

The **active** router handles VIP gateway traffic; the **standby** can take over when needed. Higher priority is preferred in election; with **preempt** enabled, a higher-priority router returning later can attempt to become active again. Verify actual state, hello/hold timers, reachability and device support. HSRP does not itself create upstream routes, return paths or internet access.

## 2. Lab topology and address plan

Use two 1941 routers, a 2960 switch and a PC. Connect PC0 → SW1 Fa0/1; R1 G0/0 → SW1 Fa0/2; R2 G0/0 → SW1 Fa0/3. All ports are access ports in VLAN 10. Choose interfaces and cables appropriate to the model.

| Device | Interface | IP / mask | Gateway / HSRP |
| --- | --- | --- | --- |
| PC0 | Fa0 | `192.168.50.10 / 255.255.255.0` | `192.168.50.1` |
| R1 | G0/0 | `192.168.50.2 / 255.255.255.0` | group 1, priority 120, preempt |
| R2 | G0/0 | `192.168.50.3 / 255.255.255.0` | group 1, priority 100 |
| Virtual gateway | VLAN 10 | `192.168.50.1` | same VIP on both routers |

Set PC0's IP, mask and gateway under **Desktop → IP Configuration**. This lab tests only gateway election and VIP reachability; no upstream destination is configured.

### SW1 configuration

```text
enable
configure terminal
hostname SW1
vlan 10
name CLIENTS
exit
interface range fastEthernet 0/1 - 3
switchport mode access
switchport access vlan 10
end
copy running-config startup-config
```

### R1 configuration

Enter `no` if the router CLI shows the initial dialog. From R1 user EXEC:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.50.2 255.255.255.0
standby 1 ip 192.168.50.1
standby 1 priority 120
standby 1 preempt
no shutdown
end
copy running-config startup-config
```

### R2 configuration

From R2 user EXEC:

```text
enable
configure terminal
hostname R2
interface gigabitEthernet 0/0
ip address 192.168.50.3 255.255.255.0
standby 1 ip 192.168.50.1
standby 1 priority 100
no shutdown
end
copy running-config startup-config
```

Adjust interface names for the model. Group ID, VIP, subnet and VLAN must match on both sides. Use the same HSRP version on R1 and R2; this example does not change the version. Accept the default filename when prompted to save.

## 3. Verify normal operation

On each router in privileged EXEC:

```text
show ip interface brief
show standby brief
show standby
```

Expect both LAN interfaces `up/up`, the same group/VIP, and normally R1 active and R2 standby after convergence. Inspect state, priority and peer in `show standby`. Exact output and timers vary by model/version. On SW1 use `show vlan brief` and `show interfaces status` to check that all three ports are up in the same VLAN. On PC0 check `ipconfig` and `ping 192.168.50.1`; an initial packet may time out during ARP.

## 4. Test failover and recovery

1. In the isolated lab, temporarily shut down R1's LAN interface in its CLI:

```text
configure terminal
interface gigabitEthernet 0/0
shutdown
end
```

2. Wait for the hold timer/convergence. On R2, run `show standby brief` to check whether it became active. From PC0, ping `192.168.50.1` again; temporary loss during failover is possible. This tests VIP election and reachability, not traffic to a remote destination.
3. Re-enable R1's interface:

```text
configure terminal
interface gigabitEthernet 0/0
no shutdown
end
```

4. Once stable, use `show standby brief` on both routers to check whether R1 becomes active again due to preempt and higher priority. Timing and behavior can vary by simulator/version. Do not claim failover succeeded without running the lab yourself.

## 5. Why is upstream failure different?

If the LAN interface remains up while the active router's WAN/upstream link fails, HSRP does not always detect that and change roles by itself. Appropriate **interface tracking** can lower priority and help trigger a role change, but commands and support vary by device. Both routers also need suitable upstream routes and remote networks need correct return paths.

The [existing English HSRP guide](../../lessons/17-hsrp-gateway-redundancy.md) describes an example with separate upstream links for R1 and R2 and an R3 test target. If building it, separately verify interfaces, forward and return routes and **which failure was actually induced**. VIP ping alone does not prove upstream failover.

## 6. Troubleshooting

- **Both routers active:** Check LAN links/VLAN, matching group and VIP, HSRP version and HSRP communication between routers.
- **VIP ping fails:** Check PC mask/gateway, VLAN ports, router IPs and interface `no shutdown`.
- **R1 does not become active after returning:** Check priority, `preempt`, state and convergence time.
- **VIP works but remote network fails:** Check upstream interfaces, routes, return paths and policy; HSRP alone does not fix these.

## 7. Quiz

<details><summary>1. Which address is the PC's default gateway?</summary>

The HSRP VIP `192.168.50.1` in this lab.
</details>
<details><summary>2. Where can active and standby state be inspected?</summary>

With `show standby brief` or `show standby`.
</details>
<details><summary>3. Why might preempt be needed?</summary>

To let a higher-priority router reclaim the active role after returning.
</details>
<details><summary>4. Does HSRP always fail over if only the WAN goes down?</summary>

No; appropriate tracking or another design may be needed.
</details>
<details><summary>5. Does successful VIP ping prove a remote service is reachable?</summary>

No; upstream and return routing and the service need separate tests.
</details>

[← Previous lesson](18-dynamic-routing-ospf.md) · [Course index](../README.md) · [Next lesson →](20-ipv6-slaac-routing.md)
