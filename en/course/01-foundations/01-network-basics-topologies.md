Language: [বাংলায় পড়ুন](../../../course/01-foundations/01-network-basics-topologies.md) | **English**

# 01. Network Basics and Topologies

**Module:** 01 — Networking Foundations  
**Time:** About 70 minutes  
**Prerequisites:** Basic computer use  
**Labs:** [Six topology Packet Tracer files](../../../pkt-files/topologies/README.md); build the first LAN yourself.

## Learning objectives

- Explain LAN, MAN, WAN and WLAN, and the roles of nodes, hosts, clients and servers.
- Distinguish switches from routers and trace local and remote traffic.
- Compare bus, star, ring, mesh, tree and hybrid topologies.
- Build and verify a small LAN in Packet Tracer.

## 1. What is a network and why use one?

A computer network is a system of connected devices that exchange information or services. In an office, people can use it to share files, printers, applications or an internet connection. This requires devices, network interfaces, a transmission medium and communication rules called protocols. Connectivity alone does not guarantee access: addressing, permissions and services must also be correct.

A **node** is a device connected to a network; a **host** typically sends or receives information using an address, such as a PC or server. Switches and routers manage network traffic. A **client** requests a service and a **server** provides one; the same computer can play both roles in different situations.

```text
PC-A (client) ---- Switch ---- Server (file service)
                      |
                    Router ---- another network
```

### Network types

| Type | Meaning and example |
| --- | --- |
| LAN | A network in a limited area, such as an office or computer lab. |
| WLAN | A LAN using wireless access, such as a laptop connected to a Wi-Fi access point. |
| MAN | A network spanning a city or metropolitan area, such as several city campuses. |
| WAN | Connects networks over a large geographical area, such as offices in different cities. The internet is a worldwide network of networks. |

Both LAN and WLAN can be local networks; the difference is primarily the access medium. LAN, MAN and WAN do not have rigid distance boundaries.

## 2. Switches and routers

A switch generally forwards Ethernet frames inside the same Layer 2 network. It learns the **source MAC address** and port of incoming frames; when the destination is unknown, it can flood a frame out other ports in the appropriate VLAN. A router uses the destination IP and its routing table to forward packets between networks. Routing and VLANs are covered later.

```text
LAN A: 192.168.10.0/24                   LAN B: 192.168.20.0/24
PC-A .10 -- SW1 -- R1 .1  [router]  .1 -- SW2 -- PC-B .10
```

PC-A can communicate locally with a host in its own subnet. When sending to PC-B on another subnet, PC-A sends the packet to its **default gateway**, R1. Successful communication also requires a route on R1 and a return path. IP, subnets and gateways are covered in the next module.

## 3. Topology: the arrangement of connections

Physical topology describes the actual arrangement of devices and cables; logical topology describes how information flows. The diagrams below are conceptual, not evidence of a Packet Tracer run.

### Bus

```text
PC0       PC1       PC2
 |         |         |
========= backbone =========
```

Nodes share a backbone. It may require less cable, but a backbone failure can have a broad impact and a shared medium can suffer collisions. This form is rare in modern switched Ethernet.

### Star

```text
       PC0
        |
PC1 -- SW1 -- PC2
        |
       PC3
```

Each endpoint has a separate link to a central device. A single endpoint cable failure can leave the others working; a central switch failure disconnects devices that depend on it. N endpoints require N links to the central switch.

### Ring

```text
SW0 ---- SW1
 |        |
SW3 ---- SW2
```

Each node connects to two neighbors in a circle. In a simple single ring, a link failure can interrupt communication; redundancy can change that behavior. In a redundant ring of modern Ethernet switches, STP can keep one path blocked to prevent loops.

### Full mesh

```text
A ------- B
| \     / |
|  \   /  |
|   \ /   |
|   / \   |
|  /   \  |
C ------- D
```

Every node connects directly to every other node. This provides more alternative paths, but increases cable and port costs. A full mesh of N nodes needs `N × (N − 1) / 2` links; four nodes need six. A partial mesh omits some possible links.

### Tree and hybrid

```text
             Core
            /    \
       Access-1  Access-2
        /  \       /  \
       PC  PC     PC  PC
```

A tree or hierarchical topology arranges connections in layers. Failure of a shared device or link higher in the tree can affect several downstream sections. A hybrid combines topologies, for example several star LANs joined by multiple links. Actual behavior depends on the design and redundancy.

<!-- IMAGE_PLACEHOLDER: optional photo of real switch ports and cables -->

## 4. Hands-on: your first LAN

**Equipment:** One 2960 switch and three PCs in Packet Tracer. This lab uses one subnet, so no router is required.

| Device | Connection | IPv4 address | Mask |
| --- | --- | --- | --- |
| PC0 | FastEthernet0 → SW1 Fa0/1 | 192.168.10.10 | 255.255.255.0 |
| PC1 | FastEthernet0 → SW1 Fa0/2 | 192.168.10.11 | 255.255.255.0 |
| PC2 | FastEthernet0 → SW1 Fa0/3 | 192.168.10.12 | 255.255.255.0 |

1. Place the devices and connect them with copper straight-through cables as shown. Wait for the link indicators to turn green.
2. On each PC, open **Desktop → IP Configuration** and set the address and mask from the table. The gateway can be left blank for this local-only lab.
3. In PC0's **Desktop → Command Prompt**, run `ipconfig` and `ping 192.168.10.11`. Then ping PC2. The first packet may time out while ARP resolves; try again.
4. Press Enter in the switch CLI and run these read-only commands:

```text
Switch> enable
Switch# show interfaces status
Switch# show mac address-table dynamic
```

Use `show interfaces status` to check that the ports are connected and in the same VLAN. After the pings, the dynamic MAC table may show active PC MAC addresses and their ports. Output varies by simulator model and version. These are IOS verification commands; do not run the PC's `ping` and `ipconfig` in the switch CLI. No switch configuration change is needed in this first lab.

### Packet flow and troubleshooting

If PC0 does not know the destination MAC, it first uses ARP to find it. The switch learns source MAC addresses and attempts to forward the frame to the correct port; PC1's reply returns along the same path. In Simulation mode, filter ARP and ICMP and use **Capture/Forward** to observe the steps.

If ping fails, check the cable and port status, matching VLAN, unique IP addresses, correct masks and whether the PCs are on. Fix local problems first; do not add a router to hide the fault. If the MAC table is empty, generate traffic and check again.

### More topology practice

The [topology lab files](../../../pkt-files/topologies/README.md) include `.pkt` files for bus, star, ring, mesh, tree and hybrid designs. Open each, count devices and links, observe packets in Simulation mode, then disconnect a link and compare the results. Check the actual devices and simulator behavior; do not infer results from the diagram alone.

## Additional practice: compare topology and failure domains

In an isolated simulator, create two separate projects or open the [topology lab files](../../../pkt-files/topologies/README.md) and first inspect their actual ports and addressing.

1. **Star:** use one switch and three PCs with unique host addresses in the same VLAN and `192.168.10.0/24`. Record PC0 ↔ PC1 and PC1 ↔ PC2 pings first. Disconnect only PC0's cable and repeat both tests: PC0 loses its link, while PC1 ↔ PC2 may normally continue. Restore the cable and retest.
2. **Switch mesh:** four switches with one link per pair have `4 × 3 / 2 = 6` physical links. Connect three PCs to separate switches in the same VLAN/subnet. After STP convergence record `show spanning-tree` and ping. Disconnect one **forwarding** inter-switch link, then inspect state and ping after convergence; disconnecting a link already blocking need not change the traffic path. Restore the link and retest.
3. For each project record devices, ports, link count, baseline, disconnected link, convergence and actual results. Physical alternate cables do not guarantee that all links forward simultaneously or that there is no packet loss. Create loops only in isolated labs, not production. This run has not been performed here in Packet Tracer.

## 5. Check your understanding

<details><summary>1. Can two PCs on the same subnet ping through a switch without a router?</summary>

Yes, provided their addresses, masks, VLAN and links are correct; local communication does not require a router.
</details>

<details><summary>2. Are a client and server always separate hardware?</summary>

No. They are service roles; one computer can perform both.
</details>

<details><summary>3. How many links does a four-node full mesh require?</summary>

`4 × 3 / 2 = 6` links.
</details>

<details><summary>4. How do the effects of a PC cable failure and a central switch failure differ in a star?</summary>

A PC cable failure normally affects just that PC; a central switch failure can disconnect every device attached to it.
</details>

<details><summary>5. What does a host use to send a packet to another subnet?</summary>

Normally its configured default gateway; the gateway also needs appropriate destination and return paths.
</details>

[Course index](../README.md) · [Next lesson →](02-osi-tcp-ip.md)
