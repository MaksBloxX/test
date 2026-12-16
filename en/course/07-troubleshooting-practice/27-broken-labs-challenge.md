Language: [বাংলায় পড়ুন](../../../course/07-troubleshooting-practice/27-broken-labs-challenge.md) | **English**

# 27. Broken Labs Challenge

**Module:** 07 — Troubleshooting and Practice<br>
**Time:** About 20–30 minutes per case<br>
**Prerequisites:** [Troubleshooting Methodology](25-troubleshooting-methodology.md), [Practice Lab Guide](26-practice-lab-guide.md)<br>
**Lab files:** [Six fault scripts and instructions](../../../pkt-files/troubleshooting/README.md). Scripts are configuration text, not broken `.pkt` files.

## Learning objectives

- Compare changes and symptoms against a known-good baseline.
- Identify route, DHCP, VLAN tag, LACP, OSPF and SSH faults.
- Make limited corrections on the correct device and verify them.
- Separate expected outcomes from your own observations.

## 1. Safety and method

These scripts deliberately change configuration and break networks. Use them **only in an isolated Packet Tracer lab or authorized simulator**, not on real networks or someone else's equipment. First save a working topology as a separate `.pkt` copy and record `show running-config`, IP/port plans and successful pings on each device. Restore the baseline if changes do not match or affect the wrong device.

```text
working baseline -> save a copy -> one fault on named device
       -> observe symptoms -> inspect show output -> fix one cause
       -> retest both directions/service -> record result
```

The scripts assume specific devices, interfaces, pools and addresses. **Check that they match** your topology and simulator model first; there is no automatic guarantee the `.pkt` and script work together. To attempt a blind challenge, ask a classmate to check the baseline and target and apply the script only to the isolated copy.

## 2. Case 01: incorrect static route

**Baseline:** [static routing lab](../../../labs/pkt/labs/lesson-02-static-routing.pkt). **Target:** R2. **Fault:** [broken-01-static-routing.ios](../../../labs/faults/broken-01-static-routing.ios). Apply only if its addresses match the R2 baseline.

**Symptom:** Ping between LANs may fail despite router interfaces being up. Inspect `show ip route`, `show running-config` and next-hop reachability on both routers; draw forward and return paths.

<details><summary>Show hint and correction</summary>

The script removes R2's `192.168.1.0/24` route and adds a `192.168.10.0/24` route. If this exact baseline matches, remove the wrong route and restore the correct route on R2:

```text
configure terminal
no ip route 192.168.10.0 255.255.255.0 10.0.0.1
ip route 192.168.1.0 255.255.255.0 10.0.0.1
end
show ip route
```

Then ping in both directions from both PCs. For a different address plan, determine the correction from your plan first; do not run these commands blindly.
</details>

## 3. Case 02: incorrect DHCP pool

**Baseline:** [DHCP lab](../../../labs/pkt/labs/lesson-03-dhcp.pkt). **Target:** R1. **Fault:** [broken-02-dhcp-starvation.ios](../../../labs/faults/broken-02-dhcp-starvation.ios). The script deletes and recreates the `OFFICE` pool; save its entire baseline first.

**Symptom:** Clients may fail to obtain a lease or receive an incorrect gateway. Compare `show ip interface brief`, `show ip dhcp pool`, `show ip dhcp binding` and running configuration.

<details><summary>Show hint and correction</summary>

The script sets pool network `192.168.11.0/24` and gateway `192.168.1.254`. Restore the correct network and gateway from the interface/approved plan; check whether DNS, exclusions and other previous pool options were also lost. Renew client leases and verify IP, mask, gateway and gateway ping.
</details>

## 4. Case 03: ROAS tag mismatch

**Baseline:** [trunk and ROAS lab](../../../labs/pkt/labs/lesson-06-trunk-inter-vlan.pkt). **Target:** R1. **Fault:** [broken-03-roas-vlan.ios](../../../labs/faults/broken-03-roas-vlan.ios). Check that G0/0.10, IP and VLAN match the baseline.

**Symptom:** Local VLAN ping works but gateway or inter-VLAN ping fails. Inspect `show running-config`, `show ip interface brief` and `show interfaces trunk` on the switch.

<details><summary>Show hint and correction</summary>

The script sets dot1Q tag `100` on G0/0.10. If the approved plan uses VLAN 10, restore the correct tag/IP on that subinterface; also check the parent interface and trunk allowed VLANs. `up/up` alone does not prove the tag is correct. Retest gateway and inter-VLAN ping in both directions.
</details>

## 5. Case 04: LACP does not bundle

**Baseline:** [switching lab](../../../labs/pkt/labs/lesson-07-switching.pkt). **Targets:** SW1 and SW2 on their separate CLIs. **Fault:** [broken-04-etherchannel-stp.ios](../../../labs/faults/broken-04-etherchannel-stp.ios). The script uses G0/1–2 and channel-group 1; first check lab models/ports.

**Symptom:** Two physical links exist but the port-channel is not bundled. Check `show etherchannel summary`, `show interfaces trunk` and member configuration on both ends.

<details><summary>Show hint and correction</summary>

Two `passive` ends do not initiate LACP negotiation. Make at least one side `active` according to the lab plan; check member speed, mode and allowed/native VLAN compatibility. Verify bundled state at both ends and connectivity after disconnecting one member.
</details>

## 6. Case 05: no OSPF neighbor

**Baseline:** [dynamic routing lab](../05-routing-redundancy-ipv6/18-dynamic-routing-ospf.md) or the [original three-router topology](../../lessons/13-dynamic-routing-ospf.md). **Target:** R2. **Fault:** [broken-05-ospf-adjacency.ios](../../../labs/faults/broken-05-ospf-adjacency.ios). The script assumes `10.0.12.0/30`, G0/1 and process 1; these do not match lesson 18's two-router plan—adapt the script first or build the matching topology.

**Symptom:** Transit ping works but there is no OSPF neighbor or remote route. Inspect `show ip ospf neighbor`, `show ip protocols`, `show ip interface brief` and the area at both ends.

<details><summary>Show hint and correction</summary>

The script makes the transit interface passive and places a specific network in area 1. Restore the transit interface to non-passive and match area/network statements at both ends according to the baseline. Verify `FULL` neighbor state, learned routes and bidirectional ping; obtain authorization before resetting a production process.
</details>

## 7. Case 06: SSH lockout

**Baseline:** [SSH lab](../06-security-mgmt-wireless-voip/22-ssh-syslog-ntp.md). **Target:** R1 console. **Fault:** [broken-06-ssh-lockout.ios](../../../labs/faults/broken-06-ssh-lockout.ios). Never run this on a remote-only device without confirmed console access.

**Symptom:** IP reachability may work while SSH login fails. From the console, inspect `show ip ssh` and VTY configuration.

<details><summary>Show hint and correction</summary>

The script removes `login local` and sets `transport input none` on VTY 0–4. Check the baseline user/keys and authorized policy, then restore `login local` and `transport input ssh` on the relevant lines. Retest SSH with the correct test user; review other VTY lines if present.
</details>

## 8. Scorecard and verification

| Case | Baseline worked? | Commands tested | Cause and correction | Retest result |
| --- | --- | --- | --- | --- |
| 01–06 | Record your result | Record your output | Record your change | Record pass/fail and time |

Fault scripts are not automatic checkers. Commands and output vary by Packet Tracer/IOS model. Do not record a pass without testing; the [original English challenge companion](../../Extras/broken-labs-challenge.md) and scripts remain available.

## 9. Quiz

<details><summary>1. Where is it safe to run a fault script?</summary>

On a saved copy in an authorized isolated simulator lab, not production.
</details>
<details><summary>2. Does the existence of one static route prove the return route is correct?</summary>

No; check destinations and next hops in both directions.
</details>
<details><summary>3. What can happen with two passive LACP ends?</summary>

Neither initiates negotiation, so the bundle may not form.
</details>
<details><summary>4. What can happen to OSPF neighbors on a passive interface?</summary>

An adjacency may not form because hellos are not sent on that interface.
</details>
<details><summary>5. What must be confirmed before the SSH lockout fault?</summary>

Console and baseline recovery access in the isolated lab.
</details>

[← Previous lesson](26-practice-lab-guide.md) · [Course index](../README.md) · [Next lesson →](../08-enterprise-capstone/28-enterprise-capstone-design.md)
