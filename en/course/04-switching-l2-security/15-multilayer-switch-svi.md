Language: [বাংলায় পড়ুন](../../../course/04-switching-l2-security/15-multilayer-switch-svi.md) | **English**

# 15. Multilayer Switches and SVIs

**Module:** 04 — Switching and Layer 2 Security  
**Time:** About 80 minutes  
**Prerequisites:** [VLAN Fundamentals](12-vlan-fundamentals.md) and [Trunks and Inter-VLAN Routing](13-trunk-inter-vlan-roas.md)  
**Lab file:** No new `.pkt` is supplied for this lesson; build and verify the topology below in Packet Tracer.

## Learning objectives

- Distinguish Layer 2 and multilayer-switch roles.
- Explain the relationship between an SVI and VLAN gateway.
- Configure two VLANs and SVIs and enable `ip routing`.
- Verify interface status, routing tables and ping in both directions.

## 1. What are a multilayer switch and an SVI?

Layer 2 switching primarily forwards frames within a VLAN using MAC addresses. A **multilayer switch** can also perform Layer 3 routing on a suitable model with appropriate configuration. A **Switch Virtual Interface (SVI)** is a virtual Layer 3 interface associated with a VLAN; its IP can be the default gateway for hosts in that VLAN. Not all switch models or simulator versions support the same features.

In the previous router-on-a-stick lab, a separate router used subinterfaces for VLAN routing. Here the multilayer switch's SVIs are gateways, and the switch itself routes packets. A trunk is needed to carry multiple VLANs to another device or switch; this single-switch lab has no trunk.

```text
 VLAN 10: 192.168.10.0/24           VLAN 20: 192.168.20.0/24
 PC0 .10 -- Fa0/1  [ 3560 multilayer switch ]  Fa0/3 -- PC2 .10
 PC1 .11 -- Fa0/2  [ SVI .10.1 <-> SVI .20.1 ] Fa0/4 -- PC3 .11
                         Layer 3 routing
```

The switch switches frames within each VLAN. When sending to another subnet, a client sends a frame to its gateway SVI; with `ip routing` enabled, the switch can forward the packet into the other VLAN according to its routing table. ACLs or other policies may restrict traffic.

## 2. Lab: two VLANs, two gateways

Use one **3560 multilayer switch** and four PCs in Packet Tracer. Connect PC0–PC3 to Fa0/1–Fa0/4 respectively using copper straight-through cables. Match the table to the actual model and port names.

| Device | Switch port / VLAN | IPv4 / mask | Gateway |
| --- | --- | --- | --- |
| PC0 | Fa0/1 / 10 | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| PC1 | Fa0/2 / 10 | `192.168.10.11 / 255.255.255.0` | `192.168.10.1` |
| PC2 | Fa0/3 / 20 | `192.168.20.10 / 255.255.255.0` | `192.168.20.1` |
| PC3 | Fa0/4 / 20 | `192.168.20.11 / 255.255.255.0` | `192.168.20.1` |
| SW1 SVI | VLAN 10 | `192.168.10.1 / 255.255.255.0` | — |
| SW1 SVI | VLAN 20 | `192.168.20.1 / 255.255.255.0` | — |

On each PC, set IP, mask and gateway under **Desktop → IP Configuration**. Run the following on the switch CLI from user EXEC; prompts are not part of the commands:

```text
enable
configure terminal
hostname SW1
vlan 10
name OFFICE
exit
vlan 20
name LAB
exit
interface range fastEthernet 0/1 - 2
switchport mode access
switchport access vlan 10
exit
interface range fastEthernet 0/3 - 4
switchport mode access
switchport access vlan 20
exit
interface vlan 10
ip address 192.168.10.1 255.255.255.0
no shutdown
exit
interface vlan 20
ip address 192.168.20.1 255.255.255.0
no shutdown
exit
ip routing
end
copy running-config startup-config
```

`interface vlan 10` and `interface vlan 20` configure the two SVIs; `ip routing` enables Layer 3 forwarding on the switch. Accept the default filename at the save prompt. Obtain authorization and check model support before changing real equipment.

## 3. Verification and packet flow

In SW1 privileged EXEC:

```text
show vlan brief
show ip interface brief
show ip route
show running-config
```

Check the correct access ports in VLANs 10 and 20. Expect both SVIs `up/up` and connected routes for `192.168.10.0/24` and `192.168.20.0/24`. SVI `no shutdown` alone may not be enough: the VLAN must be active and generally needs at least one active forwarding Layer 2 port. Verify actual state and output for your device/version.

On PC0's command prompt:

```text
ipconfig
ping 192.168.10.1
ping 192.168.20.10
```

From PC2 run `ping 192.168.20.1` and `ping 192.168.10.10`. An initial ping packet may time out during ARP resolution; retry. PC0 finds its local gateway MAC and sends a frame to it; SW1 performs a route lookup and sends a new local frame into VLAN 20. Test the return path too. No internet route is configured outside this lab.

## Controlled fault lab: SVI state and Layer 3 forwarding

First make the topology above work and save a **separate simulator copy**. Record same-VLAN PC0 ↔ PC1, both gateways and PC0 ↔ PC2 pings, `show vlan brief`, `show ip interface brief`, `show ip route` and `show running-config`. Test the two faults below one at a time only in an isolated lab, not production.

### Fault A: disable Layer 3 forwarding

On SW1:

```text
configure terminal
no ip routing
end
show running-config
show ip interface brief
show ip route
```

Retest PC0 → PC1 (same VLAN), PC0 → `192.168.10.1` and PC0 → PC2 (`192.168.20.10`). Same-VLAN switching and local gateway ping may work, but inter-VLAN forwarding is expected to fail. SVI `up/up` alone does not prove inter-VLAN routing is enabled. Exact output varies by model.

Restore SW1 using `configure terminal`, `ip routing`, `end`; retest inter-VLAN ping both ways and routes.

### Fault B: disable all VLAN 20 forwarding access links

First restore and verify the baseline. In this specific topology, confirm no other active port/trunk carries VLAN 20 besides Fa0/3–4, then on SW1:

```text
configure terminal
interface range fastEthernet 0/3 - 4
 shutdown
end
show vlan brief
show ip interface brief
show interfaces status
```

**Observe** how VLAN 20 SVI operational state and routes change; SVI autostate varies by model/platform. Restore both ports with `no shutdown`, wait for convergence and retest the SVI and PC0 ↔ PC2 ping. Another active VLAN 20 trunk or port can keep the SVI up. Record results, corrections and timing; save the correct configuration if needed. This lab has not been run here in Packet Tracer.

## 4. Troubleshooting

- **SVI down:** Check that the VLAN exists and is active, its access port is up/forwarding, and the SVI has `no shutdown`.
- **Gateway ping works but the other VLAN does not:** Check connected routes and `ip routing` using `show ip route`; verify IP, mask and gateway on both PCs.
- **Same-VLAN ping fails:** Check cables, port status, VLAN assignments, duplicate IPs and masks.
- **Traffic blocked despite routes:** Inspect applicable ACLs or other policies. If a command or feature fails in a simulator, check model/version support; do not assume it worked on real equipment.

## 5. Quiz

<details><summary>1. What is an SVI?</summary>

A virtual Layer 3 interface associated with a VLAN.
</details>
<details><summary>2. What is the VLAN 10 PC's default gateway?</summary>

In this lab, the VLAN 10 SVI at `192.168.10.1`.
</details>
<details><summary>3. Which command enables routing on the multilayer switch here?</summary>

`ip routing` in global configuration mode.
</details>
<details><summary>4. Does `no shutdown` on an SVI guarantee it will be up/up?</summary>

No; the VLAN and associated Layer 2 port must also be operational.
</details>
<details><summary>5. Why is there no trunk in this topology?</summary>

All endpoints use access ports on one switch; no single link carries multiple VLANs to another device.
</details>

[← Previous lesson](14-switching-stp-etherchannel.md) · [Course index](../README.md) · [Next lesson →](16-dhcp-snooping-dai.md)
