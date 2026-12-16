Language: [বাংলায় পড়ুন](../../../course/06-security-mgmt-wireless-voip/24-voip-ip-telephony.md) | **English**

# 24. VoIP and IP Telephony

**Module:** 06 — Security, Management, Wireless and VoIP  
**Time:** About 120 minutes  
**Prerequisites:** [DHCP](../03-cli-core-services/09-dhcp-dora.md), [VLANs and Trunks](../04-switching-l2-security/13-trunk-inter-vlan-roas.md)  
**Lab file:** No new `.pkt` is supplied; build it in Packet Tracer.

## Learning objectives

- Explain voice VLANs, data VLANs and IP phone roles.
- Understand the basics of DHCP Option 150 and CME registration.
- Configure phone-facing switch ports and a router trunk.
- Verify IP leases, extension registration and calls separately.
- Identify simulator and model-support limitations.

## 1. How does VoIP work?

**Voice over IP (VoIP)** carries voice communication over an IP network. An IP phone may need power, a network address, call-control configuration and a registered extension. This lab uses Cisco Unified Communications Manager Express (**CME**) on a router as a small call-control system. Obtaining an IP, registering an extension and reaching a connected call are **three separate outcomes**.

A **voice VLAN** separates phone traffic; a PC connected through the phone can use a different access VLAN for data. In this example DHCP **Option 150** tells phones the TFTP configuration server address. An `ephone-dn` defines a dialable directory number; `ip source-address` specifies the CME call-control source here. Real voice deployments require further quality-of-service, emergency-calling, authentication and security planning.

```text
PC0 -- Phone0 (PC port)
       Phone0 (Switch port) -- Fa0/1 [SW1] G0/1 == trunk == Fa0/0 [R1/CME]
       Phone1 (Switch port) -- Fa0/2     data VLAN 10 / voice VLAN 20
                                              DHCP option 150 -> R1 voice IP
```

## 2. Topology and address plan

In Packet Tracer use one **2811 router**, a 2960 switch, two **7960 IP Phones**, and optionally one PC. Connect SW1 G0/1 → R1 Fa0/0 as a trunk; SW1 Fa0/1–2 → the phones' **Switch** ports. Optional PC0 connects to a phone's **PC** port. Choose cables and interfaces appropriate for the device/model.

| Device | Address / mask | Purpose |
| --- | --- | --- |
| R1 Fa0/0.10 | `192.168.10.1 / 255.255.255.0` | Data VLAN gateway |
| R1 Fa0/0.20 | `192.168.20.1 / 255.255.255.0` | Voice gateway and lab TFTP/CME address |
| Phone0, Phone1 | Voice DHCP: `.21` or later available addresses | Gateway `192.168.20.1`; extensions `1001`, `1002` |
| Optional PC0 | `192.168.10.10 / 255.255.255.0` | Gateway `192.168.10.1`; static IP |

If a phone has no power, attach a compatible power adapter in its Physical tab. Which extension each phone receives can vary with registration order; do not assume Phone0 is `1001` without checking its screen.

## 3. Configure SW1

From user EXEC in the switch CLI:

```text
enable
configure terminal
hostname SW1
vlan 10
name DATA
exit
vlan 20
name VOICE
exit
interface gigabitEthernet 0/1
switchport mode trunk
switchport trunk allowed vlan 10,20
no shutdown
exit
interface range fastEthernet 0/1 - 2
switchport mode access
switchport access vlan 10
switchport voice vlan 20
spanning-tree portfast
no shutdown
end
copy running-config startup-config
```

Phone-facing Fa0/1–2 are **access ports**, not ordinary switch-to-switch trunks: a phone can use voice VLAN 20 while PC data uses VLAN 10. Use `spanning-tree portfast` only on appropriate endpoint-facing ports, not unplanned switch-to-switch links. Accept the default filename at the save prompt.

## 4. R1: ROAS, DHCP and CME

Enter `no` if the router CLI presents the initial dialog. This example assumes **2811 Fa0/0**; check interface and command support for your model.

```text
enable
configure terminal
hostname R1
interface fastEthernet 0/0
no ip address
no shutdown
exit
interface fastEthernet 0/0.10
encapsulation dot1Q 10
ip address 192.168.10.1 255.255.255.0
exit
interface fastEthernet 0/0.20
encapsulation dot1Q 20
ip address 192.168.20.1 255.255.255.0
exit
ip dhcp excluded-address 192.168.20.1 192.168.20.20
ip dhcp pool VOICE
network 192.168.20.0 255.255.255.0
default-router 192.168.20.1
option 150 ip 192.168.20.1
exit
telephony-service
max-ephones 2
max-dn 2
ip source-address 192.168.20.1 port 2000
auto assign 1 to 2
exit
ephone-dn 1
number 1001
exit
ephone-dn 2
number 1002
end
copy running-config startup-config
```

`option 150` supplies phones the lab TFTP/CME address; it does not itself prove extension registration or calling. If the device supports `create cnf-files` in `telephony-service` mode, use it as appropriate; do not claim success if unsupported. This configuration has no DHCP pool for the data VLAN, so set a static address on the optional PC.

## 5. Verify: power → lease → registration → call

1. Check both phones have power and switch links; verify cables are in their **Switch** ports.
2. On SW1 use `show interfaces trunk`, `show vlan brief` and `show running-config` to inspect trunk VLANs 10/20, access VLAN and voice VLAN commands. Do not infer voice VLAN membership solely from the `show vlan brief` port list.
3. On R1:

```text
show ip interface brief
show ip dhcp binding
show running-config
```

Inspect Fa0/0 and subinterface status and phone leases of `192.168.20.21` or later. Use `show ephone` or `show telephony-service ephone` for registration if supported; otherwise inspect phone displays.
4. Check which phone displays `1001` and `1002`. Dial `1002` from `1001` and test ringing/connected state and the reverse call. Do not claim real audio or PSTN connectivity from Packet Tracer.
5. Give optional PC0 its static IP/mask/gateway from the table and run `ping 192.168.10.1`. A successful phone call is not proof that data VLAN ping works.

## Additional lab: test registration and calls separately

Use a saved `.pkt` copy of the voice lab above. Because DHCP and CME are together on R1, both gateway and option 150 are `192.168.20.1` here; they can differ in another topology. First inspect both phones' Switch ports, adapters, SW1 Fa0/1–2 voice VLAN 20 and trunk VLANs 10/20. This test is not a real telephone or PSTN service.

| Stage | Test | What to record |
| --- | --- | --- |
| 1. Power and link | Both phone displays/links, SW1 `show interfaces trunk` | Which phones power on and whether VLAN 20 is on the trunk |
| 2. DHCP | R1 `show ip dhcp binding`; phone display/menu | Voice-subnet leases and IPs; `.21` is not guaranteed for a specific phone |
| 3. TFTP/CME | R1 `show running-config`; `option 150 ip 192.168.20.1`, `ip source-address` | Whether the pool and CME source are correct |
| 4. Registration | Extensions on phone displays; `show ephone` if supported | Which phone has `1001` and which has `1002` |
| 5. Call | Dial `1002` from the phone with `1001`, answer, then reverse | Ring and connected states, time and failures |
| 6. Data control | Static PC on phone's PC port: `ping 192.168.10.1` | Data VLAN path separately |

If a phone obtains IP but no extension, inspect pool `option 150`, voice VLAN tagging, CME `max-ephones`, `max-dn`, directory numbers and command support; allow registration time after changes. If calling fails, first check actual displayed extensions and both registrations. For PC ping failure, independently inspect access VLAN 10, trunk, PC mask/gateway rather than assuming voice registration proves data works. **Do not reconfigure the voice port as a normal trunk by assumption.**

Run diagnostics on R1; the first three are common IOS commands, the last is model-specific:

```text
show ip interface brief
show ip dhcp binding
show running-config
show ephone
```

If `show ephone` or CME commands are unsupported, use the phone GUI and remaining evidence for limited verification; do not mark unsupported checks as passed. Do not claim call success without observing both phone displays and ring/answer tests. Packet Tracer has not been run here.

## 6. Troubleshooting

- **Phone screen off:** Check its power adapter, switch link and correct physical phone port.
- **No voice IP:** Check voice VLAN, trunk allowed VLANs, router subinterface, DHCP pool and bindings.
- **IP but no extension:** Check option 150, CME source, `max-ephones`, `max-dn`, directory numbers, registration time and simulator support.
- **Wrong phone rings:** Check which extension is actually displayed; automatic assignment order is not fixed.
- **PC gateway ping fails:** Separately check the data access VLAN, trunk, router subinterface and PC static IP/gateway.

`telephony-service`, `ephone-dn`, optional commands and diagnostics can differ by Packet Tracer/IOS edition. Do not record an unsupported or untested call as successful.

## 7. Quiz

<details><summary>1. What does Option 150 provide in this lab?</summary>

The TFTP configuration server address to the phone.
</details>
<details><summary>2. Must a phone-facing port be configured as an ordinary trunk?</summary>

No; this example configures an access port with data and voice VLANs.
</details>
<details><summary>3. Does a DHCP lease guarantee a successful call?</summary>

No; extension registration and an actual call test must be verified separately.
</details>
<details><summary>4. What does `ephone-dn` define here?</summary>

A dialable directory number such as `1001`.
</details>
<details><summary>5. Is Phone0 guaranteed to receive 1001?</summary>

No; automatic assignment may depend on registration order.
</details>

[← Previous lesson](23-wireless-lan-wlc.md) · [Course index](../README.md) · [Next lesson →](../07-troubleshooting-practice/25-troubleshooting-methodology.md)
