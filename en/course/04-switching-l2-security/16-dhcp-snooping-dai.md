Language: [বাংলায় পড়ুন](../../../course/04-switching-l2-security/16-dhcp-snooping-dai.md) | **English**

# 16. DHCP Snooping and Dynamic ARP Inspection

**Module:** 04 — Switching and Layer 2 Security  
**Time:** About 90 minutes  
**Prerequisites:** [DHCP and DORA](../03-cli-core-services/09-dhcp-dora.md), [MAC and ARP](../01-foundations/03-mac-ethernet-arp.md), [VLANs](12-vlan-fundamentals.md)  
**Lab file:** No new `.pkt` is supplied for this topic; build and verify the topology below.

## Learning objectives

- Explain rogue DHCP servers and the DHCP Snooping trust boundary.
- Distinguish the snooping binding table from the DHCP server lease table.
- Understand trusted ports and bindings in Dynamic ARP Inspection (DAI).
- Verify DHCP and ARP in stages and identify simulator limitations.

## 1. DHCP Snooping and DAI

An unauthorized DHCP server can supply an incorrect gateway or DNS server. With **DHCP Snooping**, the switch marks the port towards an authorized DHCP server as trusted and normally leaves client-facing ports untrusted. A supported switch can enforce a policy that blocks DHCP server Offer/ACK messages arriving on untrusted ports. From successful DHCP exchanges, the switch can build a **binding table** containing IP, MAC, VLAN and interface information.

**Dynamic ARP Inspection (DAI)** can validate ARP packets on untrusted ports using DHCP snooping bindings or an appropriate ARP ACL. ARP on trusted ports bypasses this binding validation, so unnecessarily trusting client or rogue-server ports weakens security. Static hosts may have no DHCP binding: plan an appropriate ARP ACL or other design before enabling DAI on a real network.

> **Simulator limitation:** Some Packet Tracer versions accept DAI commands but may not enforce ARP filtering or may show it as inactive. A displayed command or successful ping does not prove DAI enforcement. Verify separately on supported real IOS switches or an appropriate emulator using counters and controlled tests.

## 2. Lab topology and plan

Use one 2960 switch, one router, two PCs and an optional rogue server. The router is the authorized DHCP server. All endpoints are in VLAN 10 and subnet `192.168.10.0/24`. Use copper straight-through cables and match interface names to the router and switch models.

```text
R1 G0/0 .1 (authorized DHCP) -- G0/1 SW1 (trusted uplink)
                                       |-- Fa0/1 -- PC0 (untrusted)
                                       |-- Fa0/2 -- PC1 (untrusted)
                                       `-- Fa0/3 -- Rogue server .254 (untrusted, optional)
```

| Device | IP / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| PC0 and PC1 | DHCP; `.21` or a later available address | `192.168.10.1` |
| Optional rogue server | `192.168.10.254 / 255.255.255.0` | `192.168.10.1` |

`.254` is excluded from DHCP for the rogue server. Conduct the test in an isolated simulator lab; do not run rogue servers or spoofed packets on a real network.

## 3. Stage A: configure DHCP and VLAN

If the router CLI displays the initial dialog, enter `no`, then run from user EXEC:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
no shutdown
exit
ip dhcp excluded-address 192.168.10.1 192.168.10.20
ip dhcp excluded-address 192.168.10.254
ip dhcp pool CLIENTS
network 192.168.10.0 255.255.255.0
default-router 192.168.10.1
end
```

In SW1 CLI:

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
exit
interface gigabitEthernet 0/1
switchport mode access
switchport access vlan 10
end
```

Select **Desktop → IP Configuration → DHCP** on PC0 and PC1. Inspect the address, mask and gateway on the PCs; run `show ip interface brief` and `show ip dhcp binding` on the router. First establish that DHCP works normally at this stage.

## 4. Stage B: DHCP Snooping

From privileged EXEC on SW1:

```text
configure terminal
ip dhcp snooping
ip dhcp snooping vlan 10
no ip dhcp snooping information option
interface gigabitEthernet 0/1
ip dhcp snooping trust
end
show ip dhcp snooping
show ip dhcp snooping binding
```

Only G0/1 toward the authorized router is trusted here; Fa0/1–3 remain untrusted. `no ip dhcp snooping information option` disables option 82 insertion in this simple lab, which can help with some Packet Tracer/router combinations; it is not universal production advice. If unsupported, consult device documentation and verify actual DHCP behavior.

Renew PC leases or reset the lab, then inspect both clients' IP/MAC/VLAN/port in `show ip dhcp snooping binding` after the DHCP exchange. The router's `show ip dhcp binding` is the **server lease table**, not the switch's snooping table. If the simulator does not show reliable bindings, record the limitation; do not assume success in the DAI stage.

### Optional: rogue DHCP test

In the isolated lab, enable a DHCP service on server `.254` at Fa0/3 that proposes a different gateway. During client renewal, check the gateway and switch counters/output to see whether rogue Offer/ACK messages from untrusted Fa0/3 are blocked. The simulator may not model this correctly; a packet not appearing in the UI alone is not proof of filtering. Turn rogue DHCP off after the test. Do not trust Fa0/3.

## 5. Stage C: DAI concepts and cautious verification

**Only** when correct DHCP client snooping bindings are visible and the device supports DAI, test on SW1 in the same isolated lab:

```text
configure terminal
ip arp inspection vlan 10
interface gigabitEthernet 0/1
ip arp inspection trust
end
show ip arp inspection
show ip arp inspection interfaces
show ip arp inspection statistics
show ip dhcp snooping binding
```

Leave client-facing ports untrusted. Under the expected real-device policy, client ARP matching the relevant binding can be forwarded, and invalid ARP can be dropped. ARP on a trusted uplink bypasses binding validation. Static hosts, expired bindings or incorrect trust settings can also break legitimate connectivity. If `show` reports inactive, unsupported or unreliable counters, report DAI enforcement as **unverified**; do not infer DAI success from DHCP Snooping results.

If connectivity is lost, disable DAI in the isolated lab and recheck:

```text
configure terminal
no ip arp inspection vlan 10
end
```

Snooping configuration remains after this rollback. On production networks, follow an approved change and recovery plan before making changes.

## Controlled rogue-DHCP test and evidence matrix

Save a **separate copy** of the previous lab. First record PC0/PC1 gateway `192.168.10.1` from legitimate R1 DHCP and, where available, client VLAN/port in SW1 `show ip dhcp snooping` and `show ip dhcp snooping binding`. Keep Fa0/3 untrusted. Test only in an isolated simulator; do not run rogue DHCP on a real network.

Connect an optional Server-PT to Fa0/3: static `192.168.10.254/24`, gateway `192.168.10.1`. Under **Services → DHCP**, create an isolated test pool: start `192.168.10.201`, mask `255.255.255.0`, maximum 10, proposed gateway `192.168.10.254`; ensure `.254` is excluded from the router's legitimate pool. This is an intentionally wrong gateway, not a production example. Keep a baseline copy before turning the rogue DHCP service On.

Renew a client lease or use a new client and observe actual IP/gateway, SW1 trusted interfaces and DHCP Offer/ACK in the simulator. Because legitimate and rogue pools serve the same VLAN, **one legitimate lease alone does not prove rogue filtering**: a DHCP race, cached lease or simulator limitation can influence the result. Where supported, gather separate evidence from switch counters and Simulation events of the untrusted Fa0/3 rogue Offer/ACK being dropped. Turn the rogue service Off afterward.

| Observation | Safe conclusion |
| --- | --- |
| Client gateway `.1`, but no rogue Offer/drop observed | A legitimate lease was obtained; filtering is not yet proven. |
| Client gateway `.254` | Policy or simulator support failed/is misconfigured; do not report success. |
| Both client bindings show correct VLAN/ports | Binding evidence exists for this run; DAI enforcement is a separate test. |
| DAI configuration appears but is inactive/no reliable counters | DAI enforcement is **unverified**. |

Before the DAI stage, check bindings and feature support. The static `.254` server has no DHCP binding; do not arbitrarily trust it. Static hosts may need a device-supported ARP ACL or another approved design for DAI. If legitimate client traffic fails after DAI, use the preceding section's `no ip arp inspection vlan 10` rollback and retest. Router `show ip dhcp binding` lease table and switch `show ip dhcp snooping binding` database are distinct. This new test has not been run here in Packet Tracer.

## 6. Troubleshooting

- **No DHCP lease:** Check links, VLAN, router pool, snooping VLAN and whether only the correct uplink is trusted.
- **Snooping binding empty:** Renew leases and check `show ip dhcp snooping binding` and device support; skip DAI if bindings are absent.
- **Gateway ping fails after DAI:** Check bindings, need for ARP ACLs, VLAN and trusted uplink; roll back in the lab.
- **Client receives rogue gateway:** Check the DHCP trust boundary and actual simulator support; do not report successful filtering.
- If configuration must persist, use `copy running-config startup-config` on the relevant device after verifying results.

## 7. Quiz

<details><summary>1. Which port is normally trusted for DHCP Snooping?</summary>

The correct uplink toward an authorized DHCP server; client ports are normally untrusted.
</details>
<details><summary>2. What can a switch snooping binding contain?</summary>

Lease-related information including client IP, MAC, VLAN and interface.
</details>
<details><summary>3. What can DAI validate using bindings?</summary>

ARP packets received on untrusted ports.
</details>
<details><summary>4. What must be considered if a static host has no DHCP binding?</summary>

On a DAI-capable network, legitimate ARP may be dropped without an appropriate ARP ACL or other design.
</details>
<details><summary>5. Does Packet Tracer accepting a DAI command prove enforcement?</summary>

No; simulator support and controlled filtering tests must be verified separately.
</details>

[← Previous lesson](15-multilayer-switch-svi.md) · [Course index](../README.md) · [Next lesson →](../05-routing-redundancy-ipv6/17-static-default-routing.md)
