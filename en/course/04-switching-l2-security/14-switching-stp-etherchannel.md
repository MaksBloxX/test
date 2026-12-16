Language: [বাংলায় পড়ুন](../../../course/04-switching-l2-security/14-switching-stp-etherchannel.md) | **English**

# 14. STP, Port Security and EtherChannel

**Module:** 04 — Switching and Layer 2 Security  
**Time:** About 120 minutes  
**Prerequisites:** [VLAN Fundamentals](12-vlan-fundamentals.md) and [Trunks and Inter-VLAN Routing](13-trunk-inter-vlan-roas.md)  
**Lab file:** [Switching `.pkt`](../../../labs/pkt/labs/lesson-07-switching.pkt). Build the three labs below as separate topologies; ports and configuration in the supplied file may differ.

## Learning objectives

- Explain Layer 2 loops, STP root bridges and blocked paths.
- Configure switch port security and inspect violations.
- Bundle two physical links with LACP EtherChannel.
- Verify actual state and connectivity in each lab.

## 1. STP: preventing loops

Redundant Layer 2 links provide alternate paths, but a loop can repeatedly circulate broadcasts, causing a broadcast storm and MAC table instability. **Spanning Tree Protocol (STP)** exchanges BPDUs to establish a loop-free logical topology; a redundant port may be excluded from forwarding. It does not physically unplug the cable.

STP elects a root bridge using bridge IDs; a lower priority makes a bridge more likely to become root, with MAC address used as a tie-breaker. Non-root switches select a port on the best path to the root; a segment can have a designated port and an alternate blocked/discarding port. Exact roles, states and convergence times vary by STP variant and topology.

```text
             SW1 (intended root)
             /                  \
           SW2 ---------------- SW3
                redundant link
      STP may exclude an alternate path from forwarding
```

### Lab A: three switches

Create VLAN 10 on three 2960 switches. Connect SW1 Fa0/23 ↔ SW2 Fa0/23, SW2 Fa0/24 ↔ SW3 Fa0/23 and SW3 Fa0/24 ↔ SW1 Fa0/24. If PCs are present, connect them to VLAN 10 access ports. Create a loop **only in an isolated Packet Tracer lab**; do not add redundant cables to a real network without authorization.

On each switch, create the VLAN and configure inter-switch trunks from user EXEC:

```text
enable
configure terminal
vlan 10
name LAB
exit
interface range fastEthernet 0/23 - 24
switchport mode trunk
switchport trunk allowed vlan 10
end
```

On SW1, try lowering its VLAN 10 root priority from privileged EXEC:

```text
configure terminal
spanning-tree vlan 10 root primary
end
show spanning-tree vlan 10
```

Run `show spanning-tree vlan 10` on SW2 and SW3 too. Inspect the root ID, bridge ID, root/designated ports and blocking or alternate/discarding state. `root primary` chooses a priority intended to make the switch root; if another switch has a still lower priority, verify the actual result. Wait for STP convergence. Disconnect a forwarding link and observe the new state; do not assume which port beforehand.

## 2. Port security

Port security can limit the number and behavior of secure MAC addresses learned or specified on a switch access port. **Sticky** learning can add learned MAC addresses to the running configuration; save the configuration if they need to persist after reload. It is not a substitute for authentication or complete network security.

Violation modes: `protect` may silently drop traffic from excess sources; `restrict` can drop it while incrementing counters/logging; `shutdown` normally places the port in error-disabled state. Support and output vary by simulator and IOS version.

### Lab B: one access port

In a new lab, connect PC0 to SW1 Fa0/1. Assign PC addresses and generate traffic by pinging another host in the same VLAN. On SW1:

```text
enable
configure terminal
interface fastEthernet 0/1
switchport mode access
switchport port-security
switchport port-security maximum 1
switchport port-security mac-address sticky
switchport port-security violation restrict
end
show port-security interface fastEthernet 0/1
show port-security address
```

After sending traffic, inspect the secure MAC and violation counter. In the lab, attach another PC and send traffic from a new source MAC on that port; observe the `restrict` mode counter/drop. Do not assume the permitted MAC will replace itself automatically. If testing `shutdown`, correct the cause after the port becomes error-disabled and, with authorization, use `shutdown` and `no shutdown` in interface mode to recover it. Check production recovery policy and user impact first. To save configuration, run `copy running-config startup-config` from privileged EXEC.

## 3. EtherChannel and LACP

**EtherChannel** uses multiple compatible physical links as one logical port-channel. **LACP** negotiates bundling with a peer; `active` on one switch and `active` or `passive` on the other can generally negotiate. Member-port speed, duplex, trunk/access mode, native VLAN and allowed VLANs must match. STP normally treats the bundle as one logical link; a single flow is not guaranteed the sum of all member bandwidth.

```text
            Fa0/23 ================= Fa0/23
        SW1       \  Port-channel 1  /       SW2
            Fa0/24 ================= Fa0/24
                  LACP trunk, VLAN 10
```

### Lab C: two switches and two links

In a new topology connect SW1 Fa0/23 ↔ SW2 Fa0/23 and SW1 Fa0/24 ↔ SW2 Fa0/24. Run the following configuration independently on both switches. This is a new lab: review any old configuration before using ports from the STP lab.

```text
enable
configure terminal
vlan 10
name LAB
exit
interface range fastEthernet 0/23 - 24
switchport mode trunk
switchport trunk allowed vlan 10
channel-group 1 mode active
exit
interface port-channel 1
switchport mode trunk
switchport trunk allowed vlan 10
end
show etherchannel summary
show interfaces trunk
show spanning-tree vlan 10
```

On both ends, inspect `show etherchannel summary` for the port-channel and bundled members; in many IOS outputs `P` means bundled. Check `show interfaces trunk` and STP state too. Attach a PC on a VLAN 10 access port on each side with addresses in the same subnet and ping. Disconnect one member and inspect the remaining member and connectivity; verify actual failover in your simulator.

### Additional lab 1: shutdown violation and safe recovery

Use a saved lab copy separate from the preceding `restrict` test. Connect only PC0 to SW1 Fa0/1 and a test host to another port in the same VLAN. First ping the test host from PC0 to teach its sticky MAC; on SW1 record the authorized MAC with `show port-security address` and `show port-security interface fastEthernet 0/1`. Replacing the PC before sticky learning fills `maximum 1` may not trigger a violation.

On SW1 only, set `shutdown` mode:

```text
enable
configure terminal
interface fastEthernet 0/1
 switchport port-security violation shutdown
end
show port-security interface fastEthernet 0/1
```

Only in the isolated lab, disconnect PC0, connect a PC with a **different MAC** to Fa0/1, and send traffic. Check the violation counter and err-disabled status with `show port-security interface fastEthernet 0/1`, `show port-security address` and `show interfaces fastEthernet 0/1`. Output and simulator support vary by model/version.

**Recovery:** remove the unauthorized PC and reconnect the original authorized PC0; after correcting the cause and obtaining appropriate authorization, on SW1:

```text
configure terminal
interface fastEthernet 0/1
 shutdown
 no shutdown
end
show port-security interface fastEthernet 0/1
show port-security address
```

Send traffic from PC0 to the test host again and verify status and connectivity. Resetting the port while the unauthorized source remains connected can cause another violation. If a sticky entry needs changing, first check the MAC, policy and device-specific command and act with authorization; do not blindly clear all secure MACs. Save the correct configuration with `copy running-config startup-config` if appropriate. Automatic `errdisable recovery` changes production policy, so this lab does not enable it.

### Additional lab 2: EtherChannel flags and STP root

On a separate copy of the preceding LACP lab, give the VLAN 10 PCs on SW1/SW2 **different** IPs in the same subnet. First run `show etherchannel summary`, `show etherchannel port-channel`, `show interfaces port-channel 1`, `show interfaces trunk` and `show spanning-tree vlan 10` on both switches. Command support and output vary by model.

| Common IOS flag | Meaning |
| --- | --- |
| `S` / `U` | Layer 2 / in use; example `Po1(SU)` |
| `P` | Physical member bundled |
| `D` / `I` | Down / stand-alone; other flags may appear |

On SW1 use `configure terminal` → `spanning-tree vlan 10 root primary` → `end` to adjust root-election priority. Rerun `show spanning-tree vlan 10` on both switches and compare the actual root ID and port-channel state; a lower priority elsewhere means the command alone does not guarantee root. Disconnect one member cable and check the remaining `P` member and ping between PCs; restore the cable and verify the bundle again. A single flow is not guaranteed to get the aggregate bandwidth of all links.

On a separate fault copy, two `passive` ends do not initiate LACP negotiation; at least one end must be `active`. Before changes check member speed/duplex, trunk mode, allowed/native VLANs and the rollback plan. Never deliberately create STP loops or cable faults in production. Neither additional lab has been run and confirmed here in Packet Tracer.

## 4. Troubleshooting

- **Unexpected STP root:** Check VLAN existence, bridge priority and `show spanning-tree vlan 10`; wait for convergence.
- **Port security violation:** Inspect `show port-security interface fastEthernet 0/1`, secure MAC, maximum and violation mode. Do not re-enable a port without understanding the cause.
- **EtherChannel does not bundle:** Check LACP mode, physical links and member configuration consistency at both ends. Use `show etherchannel summary` and `show interfaces trunk`.
- **Ping fails:** Check VLAN membership, trunk allowed lists, PC addresses/masks and STP forwarding state. Lab commands and output vary by model/version.

## 5. Quiz

<details><summary>1. Why use STP?</summary>

To establish loop-free logical paths in a redundant Layer 2 topology.
</details>
<details><summary>2. What information does STP normally use for root election?</summary>

The bridge ID: priority and MAC address.
</details>
<details><summary>3. What can port security's `restrict` mode do?</summary>

Drop violating traffic and show counters/logs.
</details>
<details><summary>4. What does LACP do?</summary>

It helps negotiate compatible member links into an EtherChannel.
</details>
<details><summary>5. Does one EtherChannel flow get all member bandwidth?</summary>

Not necessarily; load distribution depends on the device's hashing method.
</details>

[← Previous lesson](13-trunk-inter-vlan-roas.md) · [Course index](../README.md) · [Next lesson →](15-multilayer-switch-svi.md)
