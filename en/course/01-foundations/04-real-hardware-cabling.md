Language: [বাংলায় পড়ুন](../../../course/01-foundations/04-real-hardware-cabling.md) | **English**

# 04. Real Hardware and Cabling

**Module:** 01 — Networking Foundations  
**Time:** About 75 minutes  
**Prerequisites:** [MAC, Ethernet and ARP](03-mac-ethernet-arp.md)  
**Lab:** Build the topology below in Packet Tracer; make real cables under an instructor's supervision.

## Learning objectives

- Identify routers, switches, hubs, access points and their ports.
- Compare Ethernet, console, fibre, coaxial and serial media.
- Explain T568A/T568B and straight-through versus crossover cables.
- Understand rack and patch-panel basics and safe link verification.

## 1. Devices and ports

A router forwards packets between networks. A switch forwards frames between LAN ports; a managed switch can have VLAN and management configuration. A hub is an older shared-medium device: it repeats incoming signals to other ports rather than selectively forwarding with a MAC table like a switch. An access point connects wireless clients to a LAN.

```text
Internet/WAN -- Router -- Switch -- PC
                           |   \-- Access point ))) Laptop
                           +------ Server
```

Besides Ethernet ports, a device can have a **console port** for local management, an uplink/SFP slot for fibre or another compatible transceiver, and power connections. Labels and features vary by model. A lit link LED does not prove that IP or an application works.

## 2. Copper Ethernet and pinouts

Twisted-pair wires are twisted together in pairs, helping reduce interference. The common 8P8C Ethernet connector is often called RJ-45. Actual speeds and distances for Cat5e, Cat6 and similar cable depend on cable, installation and standard; a common copper Ethernet channel limit is approximately 100 metres, but this is not universal across all technologies.

Wire colors from pin 1 to 8 with the connector in the standard orientation:

| Pin | T568A | T568B |
| --- | --- | --- |
| 1 | White/Green | White/Orange |
| 2 | Green | Orange |
| 3 | White/Orange | White/Green |
| 4 | Blue | Blue |
| 5 | White/Blue | White/Blue |
| 6 | Orange | Green |
| 7 | White/Brown | White/Brown |
| 8 | Brown | Brown |

The same standard at both ends generally makes a **straight-through** cable; A at one end and B at the other makes a **crossover**. Many modern Ethernet interfaces support auto-MDIX, so a cable type that would otherwise be wrong may work; check device support. Do not excessively untwist pairs, and follow the manufacturer's bend and pull limits.

```text
Straight:  T568B [1 2 3 4 5 6 7 8] ---- [1 2 3 4 5 6 7 8] T568B
Crossover: T568A [1 2 3 4 5 6 7 8] ---- [1 2 3 4 5 6 7 8] T568B
```

## 3. Console, fibre and other media

Console/rollover or USB console connections are for management, not ordinary Ethernet data links. A suitable driver and terminal settings are needed; many Cisco devices default to `9600`, `8 data bits`, `no parity`, `1 stop bit`, `no flow control`, but check the model's documentation.

Fibre carries data as light; single-mode or multimode fibre, optics and connectors must be compatible at both ends. SFP is a removable transceiver form factor, not the fibre cable itself. Keep fibre ends clean and **never look into fibre or optical ports**. Coaxial cable and serial interfaces appear in older or specialized uses; use appropriate connectors and configuration for the model and service.

<!-- IMAGE_PLACEHOLDER: optional photo of Ethernet, console and fibre connectors -->

## 4. Racks and patch panels

```text
[ Patch panel ] --- short patch cable --- [ Switch ]
       |                                   |
  structured cable                   uplink / router
       |
  wall outlet --- PC
```

A patch panel organizes structured cable termination; it is not itself a switch. With a switch, patch panel, cable manager and UPS in a rack, port labels, ventilation, grounding and power planning matter. A crimp tool, stripper and cable tester can be used to make and test cables; follow site safety rules and seek trained help for real installations.

## 5. Packet Tracer lab and verification

1. Place a PC, 2960 switch and router. Use copper straight-through cables for PC Fa0 → switch Fa0/1 and switch Fa0/24 → router GigabitEthernet0/0. Use the actual interface name if the router model differs.
2. In PC Desktop → IP Configuration set IP `192.168.10.10`, mask `255.255.255.0` and gateway `192.168.10.1`.
3. Enter this router configuration, changing the interface name to match your topology:

```text
Router> enable
Router# configure terminal
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# ip address 192.168.10.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# end
Router# show ip interface brief
```

4. Check that the interface is `up/up` and the switch ports are connected. On the PC command prompt, `ping 192.168.10.1`. The first ping may time out during ARP; try again.

```text
Switch> enable
Switch# show interfaces status
Switch# show mac address-table dynamic
```

**If it fails:** Check the right port and cable, router `no shutdown`, addresses/masks and link indicators. On real hardware, check power, use a cable tester for the wire map and inspect speed/duplex. Obtain permission before applying example configurations to real equipment; commands and output can differ by simulator and device model.

## Additional practice: what evidence should you collect for a down link?

In the preceding PC–switch–router lab, first record a working baseline port map, `show ip interface brief`, `show interfaces status`, PC `ipconfig` and gateway ping. Then disconnect the router–switch cable **only on a separate isolated simulator copy** and repeat the commands. Restore the cable and retest status and ping, allowing time for STP/link convergence. This is a simulator observation, not real cable certification.

| Symptom | Check first | Avoid assuming |
| --- | --- | --- |
| Router interface `administratively down` | `show running-config` on the correct interface; `no shutdown` if authorized | Enabling the interface does not guarantee the peer/cable is healthy. |
| Interface `down/down` | Power, ports, cable and link status at both ends | This output alone does not identify a specific faulty cable. |
| Link up, ping fails | IP/mask, VLAN, gateway and policy | A green LED does not prove application or IP connectivity. |
| Intermittent errors | Appropriate interface counters, speed/duplex and authorized cable testing | Counters may be old; compare a timed baseline with later values. |

On real hardware obtain change approval and check port labels and impact before disconnecting cables or patch cords. Do not attach cable testers or loopback devices blindly to live services; never look into an optical port/fibre. Output and port names vary by model. This additional Packet Tracer run has not been performed here.

## 6. Check your understanding

<details><summary>1. What is the main difference between a hub and switch?</summary>

A hub repeats signals; a switch can use its MAC table to forward frames selectively.
</details>

<details><summary>2. What cable type has T568B at both ends?</summary>

Generally straight-through.
</details>

<details><summary>3. Is a console cable synonymous with an Ethernet data cable?</summary>

No; a console connection is for local management, even if connectors look similar.
</details>

<details><summary>4. Are an SFP and a fibre cable the same thing?</summary>

No; SFP is a transceiver form factor and the cable is a separate medium.
</details>

<details><summary>5. Does a patch panel forward frames like a switch?</summary>

No; it organizes cable terminations.
</details>

[← Previous lesson](03-mac-ethernet-arp.md) · [Course index](../README.md) · [Next lesson →](../02-ipv4-subnetting/05-ipv4-addressing.md)
