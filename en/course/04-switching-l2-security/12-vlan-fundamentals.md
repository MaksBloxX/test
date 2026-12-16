Language: [বাংলায় পড়ুন](../../../course/04-switching-l2-security/12-vlan-fundamentals.md) | **English**

# 12. VLAN Fundamentals and Isolation

**Module:** 04 — Switching and Layer 2 Security  
**Time:** About 75 minutes  
**Prerequisites:** [MAC, Ethernet and ARP](../01-foundations/03-mac-ethernet-arp.md), [Router CLI](../03-cli-core-services/08-router-cli-basics.md)  
**Lab file:** [VLAN `.pkt`](../../../labs/pkt/labs/lesson-05-vlan.pkt); alternatively build the topology below.

## Learning objectives

- Explain the relationship between VLANs and broadcast domains.
- Create VLANs on a switch and assign access ports.
- Test communication within a VLAN and isolation between VLANs.
- Diagnose problems using VLAN, port state and MAC tables.

## 1. What is a VLAN?

A **Virtual LAN (VLAN)** divides switch ports into separate Layer 2 broadcast domains. For example, office and lab endpoints can occupy separate VLANs on one physical switch. A switch does not normally forward a VLAN's broadcasts into another VLAN. VLANs are often planned alongside subnets, but a VLAN is a Layer 2 concept and an IPv4 subnet is a Layer 3 concept; they are not the same thing.

An **access port** normally connects an endpoint to one data VLAN. Communication between VLANs requires appropriate Layer 3 routing and policy; this lab has no router or inter-VLAN routing, so cross-VLAN ping is expected to fail. VLAN separation alone is not a complete security policy.

```text
       One physical switch, two Layer 2 broadcast domains

 PC0 .10 -- Fa0/1 [ VLAN 10 | VLAN 20 ] Fa0/3 -- PC2 .10
 PC1 .11 -- Fa0/2 [          SW1      ] Fa0/4 -- PC3 .11
  192.168.10.0/24                    192.168.20.0/24
```

## 2. Lab: two VLANs

Use one 2960 switch and four PCs. Connect the PCs with copper straight-through cables to the ports below. Allow time for switch ports to become active.

| PC | Switch port | VLAN | IPv4 / mask |
| --- | --- | --- | --- |
| PC0 | Fa0/1 | 10 | `192.168.10.10 / 255.255.255.0` |
| PC1 | Fa0/2 | 10 | `192.168.10.11 / 255.255.255.0` |
| PC2 | Fa0/3 | 20 | `192.168.20.10 / 255.255.255.0` |
| PC3 | Fa0/4 | 20 | `192.168.20.11 / 255.255.255.0` |

Enter a static address and mask on each PC under **Desktop → IP Configuration**. Leave default gateways blank for this isolation lab; no gateway or routing is configured here.

### Switch configuration

From the switch CLI's user EXEC prompt, run the commands below. Match port names to your model; prompts are not part of the commands.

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
end
copy running-config startup-config
```

`interface range fastEthernet 0/1 - 2` applies the same commands to both selected ports; adjust ranges to match the topology when adding ports. `switchport mode access` makes a port an access port; `switchport access vlan` sets its data VLAN. Accept the default filename at the save prompt.

## 3. Verification

On the switch in privileged EXEC:

```text
show vlan brief
show interfaces status
show mac address-table dynamic
```

In `show vlan brief`, check Fa0/1–2 under VLAN 10 and Fa0/3–4 under VLAN 20. Check connected-port status with `show interfaces status`. After generating traffic, the dynamic MAC table may show each PC MAC against its VLAN and port; exact output differs by simulator and model.

On PC0's command prompt:

```text
ipconfig
ping 192.168.10.11
ping 192.168.20.10
```

Also run `ping 192.168.20.11` from PC2. Expect PC0 → PC1 and PC2 → PC3 to succeed; PC0 → PC2 should fail because this lab has no gateway or routing between them. The first ping packet may time out during ARP resolution; retry. Cross-VLAN ping failure alone does not prove the switch VLAN configuration is correct; inspect the VLAN table and port assignments too.

## 4. Troubleshooting

- **Same-VLAN ping fails:** Check PC addresses/masks, duplicate IPs, cables, port state and whether both ports are in the same VLAN.
- **Expected port missing from a VLAN:** Inspect `show vlan brief` and running configuration, then set `switchport access vlan` on the correct interface.
- **MAC table is empty:** Generate traffic with ping first; dynamic entries age out.
- **Inter-VLAN communication needed:** This lab has no gateway; the next trunk and inter-VLAN routing lesson adds one. Simply using the same IP subnet does not remove the VLAN boundary.

## Additional lab: identify and restore a wrong access VLAN

Make the four-PC topology above work and save a separate `.pkt` copy. Record PC0 → PC1 and PC2 → PC3 ping, plus `show vlan brief`, `show interfaces status` and `show mac address-table dynamic` on SW1. Confirm PC0/PC1 are both in `192.168.10.0/24` and Fa0/1–2 are in VLAN 10.

Only in the isolated lab, intentionally assign SW1 Fa0/2 to the wrong VLAN 20; do not change PC1's IP:

```text
enable
configure terminal
interface fastEthernet 0/2
 switchport access vlan 20
end
show vlan brief
show interfaces fastEthernet 0/2 switchport
```

Repeat `ping 192.168.10.11` from PC0. Even though both IPs are in the same subnet, their access ports are separated at Layer 2 by different VLANs, so expect the baseline ping to fail. Generate traffic from PC1 and inspect which VLAN/port learns its MAC in `show mac address-table dynamic`; if the old entry does not change immediately, allow for traffic and aging. PC1 still has `192.168.10.11/24` in VLAN 20, which does not match PC2/PC3's `/24` plan—moving it to the wrong VLAN alone does not make IP communication with them work.

**Restore:** on SW1 run `configure terminal` → `interface fastEthernet 0/2` → `switchport access vlan 10` → `end`. Retest `show vlan brief` and PC0 ↔ PC1 ping both ways; retry after initial ARP/STP delay. Consider saving only after the correct configuration is restored. Do not introduce this fault on real devices. This run has not been performed here in Packet Tracer.

## 5. Quiz

<details><summary>1. What does a VLAN separate?</summary>

A Layer 2 broadcast domain.
</details>
<details><summary>2. Which command assigns a data VLAN to an access port?</summary>

`switchport access vlan <id>` in interface configuration mode.
</details>
<details><summary>3. What is needed to communicate between VLAN 10 and VLAN 20?</summary>

Appropriate Layer 3 routing and gateways, subject to applicable policy.
</details>
<details><summary>4. Which command displays the ports in each VLAN?</summary>

`show vlan brief`.
</details>
<details><summary>5. Are a VLAN and an IPv4 subnet the same thing?</summary>

No; a VLAN is a Layer 2 broadcast domain, while an IPv4 subnet is a Layer 3 addressing concept.
</details>

[← Previous lesson](../03-cli-core-services/11-ftp-email-shared-printer.md) · [Course index](../README.md) · [Next lesson →](13-trunk-inter-vlan-roas.md)
