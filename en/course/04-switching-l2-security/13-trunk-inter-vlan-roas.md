Language: [বাংলায় পড়ুন](../../../course/04-switching-l2-security/13-trunk-inter-vlan-roas.md) | **English**

# 13. Trunks and Inter-VLAN Routing

**Module:** 04 — Switching and Layer 2 Security  
**Time:** About 90 minutes  
**Prerequisites:** [VLAN Fundamentals](12-vlan-fundamentals.md), [Router CLI](../03-cli-core-services/08-router-cli-basics.md)  
**Lab file:** [Trunk and inter-VLAN `.pkt`](../../../pkt-files/labs/lesson-06-trunk-inter-vlan.pkt); its ports/IPs may differ if you build the topology below.

## Learning objectives

- Explain the difference between access ports and 802.1Q trunks.
- Create a trunk carrying VLANs between two switches.
- Configure VLAN gateways using router-on-a-stick.
- Verify trunks, subinterfaces, routing and client gateways.

## 1. Trunks and 802.1Q

An access port normally connects an endpoint to one data VLAN. A **trunk** carries multiple VLANs on one link; an 802.1Q tag identifies a frame's VLAN. On a typical 802.1Q trunk, native VLAN traffic can be untagged by default. This lab leaves the default native VLAN 1 unchanged and uses only VLANs 10 and 20 for user traffic; native VLAN and allowed VLAN settings must be compatible at both trunk ends. On a real network, plan the native VLAN and allowed list according to security policy.

**Inter-VLAN routing** uses a Layer 3 device to send packets between subnets. With **router-on-a-stick (ROAS)**, multiple subinterfaces on one router physical interface receive traffic by VLAN over a trunk. Each subinterface has a VLAN tag and the gateway IP for its subnet.

```text
 PC0 (VLAN 10) -- Fa0/1 SW1 G0/2 == trunk == G0/1 SW2 G0/2 == trunk == R1 G0/0
                                                  |
                                                Fa0/1
                                                  |
                                            PC1 (VLAN 20)
```

In the diagram, connect PC1 to SW2 access port Fa0/1; it is not connected to the trunk port. R1 subinterfaces `.10` and `.20` are interface numbers, not IP addresses.

## 2. Lab plan

Use two 2960 switches, one 1941 router and two PCs. Select appropriate Ethernet cables/ports in Packet Tracer for switch-to-switch and switch-to-router links; use copper straight-through for PC-to-switch. Wait for link indicators to become active.

| Link / device | Port and configuration |
| --- | --- |
| PC0 → SW1 | PC0 Fa0 → SW1 Fa0/1, access VLAN 10 |
| SW1 → SW2 | SW1 G0/2 → SW2 G0/1, trunk VLAN 10,20 |
| SW2 → R1 | SW2 G0/2 → R1 G0/0, trunk VLAN 10,20 |
| PC1 → SW2 | PC1 Fa0 → SW2 Fa0/1, access VLAN 20 |
| PC0 | `192.168.10.10 / 255.255.255.0`, gateway `192.168.10.1` |
| PC1 | `192.168.20.10 / 255.255.255.0`, gateway `192.168.20.1` |
| R1 G0/0.10 | VLAN 10, `192.168.10.1 / 255.255.255.0` |
| R1 G0/0.20 | VLAN 20, `192.168.20.1 / 255.255.255.0` |

### SW1 configuration

Run in SW1's CLI from user EXEC; prompts are not part of the commands:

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
interface fastEthernet 0/1
switchport mode access
switchport access vlan 10
exit
interface gigabitEthernet 0/2
switchport mode trunk
switchport trunk allowed vlan 10,20
end
copy running-config startup-config
```

### SW2 configuration

```text
enable
configure terminal
hostname SW2
vlan 10
name OFFICE
exit
vlan 20
name LAB
exit
interface fastEthernet 0/1
switchport mode access
switchport access vlan 20
exit
interface range gigabitEthernet 0/1 - 2
switchport mode trunk
switchport trunk allowed vlan 10,20
end
copy running-config startup-config
```

`switchport trunk allowed vlan 10,20` replaces the list; on a real network check whether existing VLANs would be removed before using it. Accept the default filename at the save prompt.

### R1 configuration

If the router CLI presents the initial dialog, enter `no`. Match interface names to the model and run:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
no ip address
no shutdown
exit
interface gigabitEthernet 0/0.10
encapsulation dot1Q 10
ip address 192.168.10.1 255.255.255.0
exit
interface gigabitEthernet 0/0.20
encapsulation dot1Q 20
ip address 192.168.20.1 255.255.255.0
end
copy running-config startup-config
```

The physical interface is enabled without an IP here; `encapsulation dot1Q` sets the VLAN ID for each subinterface. No gateway for VLAN 1 is configured in this lab. Set the table's static IP, mask and gateway on PC0 and PC1 under **Desktop → IP Configuration**.

## 3. Verification and packet flow

On both switches in privileged EXEC:

```text
show vlan brief
show interfaces trunk
show interfaces status
show mac address-table dynamic
```

Check the access-port VLANs in `show vlan brief`. In `show interfaces trunk`, check trunking and that VLANs 10/20 are allowed and forwarding; do not expect trunk ports in the access-VLAN port list. Wait for STP convergence.

On the router:

```text
show ip interface brief
show ip route
show running-config
```

Check G0/0 and the subinterfaces are active and both subnets appear as connected routes. Exact output varies by model/version. From PC0 run `ping 192.168.10.1`, then `ping 192.168.20.10`; from PC1 run `ping 192.168.20.1` and `ping 192.168.10.10`. An initial packet can time out during ARP.

PC0 recognizes that PC1 is on another subnet and sends a frame to its gateway. SW1 and SW2 carry VLAN 10 on their trunks to R1. R1 routes the packet and sends a VLAN 20 frame through SW2 to PC1; the reply returns in the opposite direction. Verify these results yourself in Packet Tracer.

## 4. Troubleshooting

- **Gateway ping fails:** Check PC mask/gateway, access VLAN, trunk allowed list, router parent `no shutdown` and correct subinterface tags.
- **One VLAN works, the other fails:** Check the VLAN exists on both switches, is allowed/forwarding on trunks, and inspect subinterface IP/mask.
- **Cross-VLAN ping fails:** Check both PC gateways, routing table and gateway pings in both directions; inspect ACLs if present.
- **Trunk is not up:** Check ports/cables, trunk mode on both sides, native VLAN and switch-model command support.
- This lab has no external network or internet route; successful inter-VLAN ping does not prove internet access.

## 5. Quiz

<details><summary>1. What is the purpose of a trunk?</summary>

To carry multiple VLANs on one link.
</details>
<details><summary>2. Which command sets the VLAN 10 tag in ROAS?</summary>

`encapsulation dot1Q 10` on the corresponding router subinterface.
</details>
<details><summary>3. What should a PC's gateway be?</summary>

The router subinterface IP for its own VLAN/subnet.
</details>
<details><summary>4. Where can allowed and forwarding trunk VLANs be inspected?</summary>

With `show interfaces trunk` on the switch.
</details>
<details><summary>5. Is it correct to assume native VLAN traffic is always tagged?</summary>

No; on a typical 802.1Q trunk, native VLAN traffic can be untagged by default.
</details>

[← Previous lesson](12-vlan-fundamentals.md) · [Course index](../README.md) · [Next lesson →](14-switching-stp-etherchannel.md)
