Language: [বাংলায় পড়ুন](../../../course/04-switching-l2-security/13-trunk-inter-vlan-roas.md) | **English**

# 13. Trunks and Inter-VLAN Routing

**Module:** 04 — Switching and Layer 2 Security  
**Time:** About 90 minutes  
**Prerequisites:** [VLAN Fundamentals](12-vlan-fundamentals.md), [Router CLI](../03-cli-core-services/08-router-cli-basics.md)  
**Lab file:** [Trunk and inter-VLAN `.pkt`](../../../labs/pkt/labs/lesson-06-trunk-inter-vlan.pkt); its ports/IPs may differ if you build the topology below.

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

## Additional lab: trunk allowed-VLAN fault

This section applies only to the **two-switch ROAS topology** above, not the single-switch office lab below. Save a separate baseline `.pkt` copy. First verify VLANs 10/20 on SW1 G0/2 ↔ SW2 G0/1 and SW2 G0/2 ↔ R1 G0/0 trunks, VLAN existence on both switches, PC0/PC1 gateways and inter-VLAN ping in both directions. Record `show interfaces trunk` and `show vlan brief` on both switches.

Only on the isolated copy, remove VLAN 10 from **SW1 G0/2**:

```text
enable
configure terminal
interface gigabitEthernet 0/2
 switchport trunk allowed vlan remove 10
end
show interfaces trunk
```

Inspect allowed and forwarding VLAN lists on both switch ends. From PC0 (VLAN 10 on SW1), ping to gateway `192.168.10.1` and PC1 `192.168.20.10` may fail as expected; PC1's ping to its own gateway `192.168.20.1` may still work because that path does not cross the SW1–SW2 link. Ping failure alone does not prove root cause: compare trunk lists with the baseline.

**Restore only the removed VLAN:** on SW1:

```text
configure terminal
interface gigabitEthernet 0/2
 switchport trunk allowed vlan add 10
end
show interfaces trunk
```

Verify VLANs 10 and 20 are again expected allowed/forwarding and retest gateways and inter-VLAN ping in both directions. `add`/`remove` modify part of the list; `switchport trunk allowed vlan 10,20` can replace the entire allowed list. On real networks, complete baseline, authorization and rollback planning are essential before changes. Commands and convergence vary by simulator/version; this lab has not been run here.

## Integrated lab: VLAN, DHCP, DNS and HTTP office

This uses a **separate topology and address plan** from the preceding lab; do not mix the configurations. Use router R1, switch SW1, PC0, PC1 and Server0. The scenario from the earlier [office project](../../lessons/08-final-project.md) is incorporated here; alternatively open the retained [Packet Tracer file](../../../labs/pkt/labs/lesson-08-final-project.pkt) and first inspect its actual state and ports. Build and test the steps below yourself.

```text
 R1 G0/0 -- trunk -- G0/1 SW1
                         |-- Fa0/1 PC0     VLAN 10, DHCP
                         |-- Fa0/2 PC1     VLAN 20, DHCP
                         `-- Fa0/3 Server0 VLAN 10, 192.168.10.100
```

| Device | IP / mask | Gateway / DNS |
| --- | --- | --- |
| R1 G0/0.10 | `192.168.10.1/24` | VLAN 10 gateway |
| R1 G0/0.20 | `192.168.20.1/24` | VLAN 20 gateway |
| PC0 / PC1 | DHCP, VLAN 10 / 20 respectively | `.10.1` / `.20.1`; DNS `192.168.10.100` |
| Server0 | `192.168.10.100/24` static | gateway `192.168.10.1`, DNS `192.168.10.100` |

Connect PC and server FastEthernet to the specified SW1 access ports and R1 G0/0 to SW1 G0/1 with copper straight-through cables; check interface names for your model. On **SW1 CLI**:

```text
enable
configure terminal
hostname SW1
vlan 10
 name CSE
 exit
vlan 20
 name EEE
 exit
interface fastEthernet 0/1
 switchport mode access
 switchport access vlan 10
 exit
interface fastEthernet 0/2
 switchport mode access
 switchport access vlan 20
 exit
interface fastEthernet 0/3
 switchport mode access
 switchport access vlan 10
 exit
interface gigabitEthernet 0/1
 switchport mode trunk
 exit
end
copy running-config startup-config
show vlan brief
show interfaces trunk
```

On **R1 CLI**, for exactly this isolated lab plan:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 no shutdown
 exit
interface gigabitEthernet 0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
 exit
interface gigabitEthernet 0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
 exit
ip dhcp excluded-address 192.168.10.1 192.168.10.100
ip dhcp excluded-address 192.168.20.1 192.168.20.10
ip dhcp pool VLAN10
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 dns-server 192.168.10.100
 exit
ip dhcp pool VLAN20
 network 192.168.20.0 255.255.255.0
 default-router 192.168.20.1
 dns-server 192.168.10.100
 exit
end
copy running-config startup-config
show ip interface brief
show ip route
show ip dhcp binding
show ip dhcp pool
```

Accept the default filename at both save prompts. Under Server0 → **Desktop → IP Configuration**, set the static values in the table; under **Services → DNS → On**, add A record `www.office.local` → `192.168.10.100`. Turn **Services → HTTP → On** and optionally add your own lab heading to `index.html`. Select **Desktop → IP Configuration → DHCP** on both PCs. After exclusions, leases may commonly start at `.10.101` and `.20.11`, but prior leases or simulator behavior can change them; check the actual values with `ipconfig`.

From PC0 `ping 192.168.10.1`, from PC1 `ping 192.168.20.1`, and from both PCs `ping 192.168.10.100` and each other's **actual DHCP addresses**. In both browsers test `http://192.168.10.100` and `http://www.office.local`. If the IP site works but the name does not, inspect client DNS, DNS service and A record; if neither works, check IP/gateway, trunk, tags and HTTP service. For a new site, check its DNS record and corresponding server's HTTP separately. The first ping can time out during ARP; do not use an exact TTL as the only success criterion. Saving configuration is for reboot persistence; it does not fix currently incorrect routing. No Packet Tracer results here have been run and confirmed.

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
