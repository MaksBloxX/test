Language: [বাংলায় পড়ুন](../../../course/01-foundations/03-mac-ethernet-arp.md) | **English**

# 03. MAC Addresses, Ethernet and ARP

**Module:** 01 — Networking Foundations  
**Time:** About 70 minutes  
**Prerequisites:** [OSI and TCP/IP](02-osi-tcp-ip.md)  
**Lab:** Build the topology below yourself in Packet Tracer.

## Learning objectives

- Distinguish the roles of MAC and IP addresses.
- Explain Ethernet frames and how a switch learns MAC addresses.
- Follow an IPv4 ARP request and reply.
- Verify local communication using the MAC table and ARP cache.

## 1. MAC addresses

An Ethernet interface MAC address is commonly 48 bits, written as six hexadecimal octets, for example `00:11:22:33:44:55`. In many addresses the initial portion is associated with a manufacturer's organizationally unique identifier (OUI); locally administered and changeable MAC addresses also exist, so do not assume it is always a permanent identity.

**Unicast** addresses one destination interface, **broadcast** everyone in the local broadcast domain, and **multicast** a group. The Ethernet broadcast MAC is `ff:ff:ff:ff:ff:ff`. A switch uses MAC addresses for local frame delivery; IP addresses identify networks and hosts for routing.

## 2. Ethernet frames and switches

```text
[Destination MAC | Source MAC | EtherType | Payload | FCS]
                       Ethernet frame (simplified)
```

EtherType commonly identifies the payload protocol, such as IPv4 or ARP; VLAN tagging adds a field. FCS helps detect errors but does not itself retransmit a frame.

A switch learns the **source MAC** and ingress port of incoming frames within a VLAN. It forwards a known destination to its port; it floods unknown unicast or broadcast to other appropriate ports in that VLAN. Dynamic entries can age out after a period of inactivity.

```text
PC-A .10 ---- Fa0/1 [ SW1 ] Fa0/2 ---- PC-B .11
                          \-- Fa0/3 ---- PC-C .12
                  VLAN 1, 192.168.10.0/24
```

## 3. ARP: IPv4 to local MAC

An IPv4 host uses ARP when it does not know the MAC of a local next-hop IP. For a destination on the same subnet it needs the host's MAC; for another subnet it normally needs the default gateway's MAC. IPv6 uses Neighbor Discovery instead of ARP.

1. PC-A looks in its cache for PC-B's IP-to-MAC mapping. If absent, it broadcasts an ARP request: “Who has 192.168.10.11?”
2. The switch floods the request to other ports in the same VLAN. PC-B recognizes its address and sends a unicast ARP reply with its MAC.
3. PC-A caches the mapping and sends an Ethernet frame containing the ICMP packet to PC-B's MAC. The switch learns source MACs in both directions.
4. If a mapping is already cached, a new ARP event may not appear; the entry is not permanent.

```text
PC-A                 SW1                  PC-B
  |-- ARP request --->|--- broadcast ------>|
  |<-- unicast reply -|<--------------------|
  |-- ICMP frame ---->|--- known port ------>|
```

After a router, the Layer 2 frame changes for the next link; the end-to-end IP destination normally stays the same. NAT can also change IP addresses.

## 4. Packet Tracer lab

**Devices:** One 2960 switch and three PCs. Use copper straight-through cables to connect PC-A, B and C to SW1 Fa0/1, Fa0/2 and Fa0/3. Under each PC's Desktop → IP Configuration, set `192.168.10.10`, `.11`, `.12` respectively and mask `255.255.255.0`. This local lab does not need a gateway.

1. Once the links are green, run these on PC-A under **Desktop → Command Prompt**:

```text
ipconfig /all
arp -a
ping 192.168.10.11
arp -a
```

Support for `ipconfig /all` can vary by simulator version; use `ipconfig` if needed. The first ping packet can time out during ARP. After pinging, look for the `.11` MAC mapping in the ARP table.

2. Run these in the SW1 CLI:

```text
Switch> enable
Switch# show interfaces status
Switch# show mac address-table dynamic
```

Check connected ports and dynamic MAC/port entries. Exact addresses and output depend on your lab. The PC and switch have separate command prompts.

3. Filter ARP and ICMP in Simulation mode and use **Capture/Forward**. If entries were already cached, reset the relevant simulation or clear the ARP cache and try again. Observe why PC-C receives the request but normally does not reply.

### Troubleshooting

- If ping fails, check cable, port status, VLAN membership, masks and unique addresses.
- If no ARP mapping appears, check the destination IP and that PC-B is running.
- If the MAC table is empty, generate traffic and check again; entries can age out.
- For a remote destination it is normal to see the gateway's MAC rather than the remote host's MAC.

## Additional lab: compare ARP for local and remote destinations

Instead of the preceding three-PC same-subnet lab, build a **new topology**: PC-A → SW1 → R1 G0/0, R1 G0/1 → SW2 → PC-B. Match router 1941 port names to your model and connect cables.

```text
PC-A .10 -- SW1 -- R1 G0/0 .1 | R1 G0/1 .1 -- SW2 -- PC-B .10
  192.168.10.0/24                      192.168.20.0/24
```

PC-A `192.168.10.10/24`, gateway `192.168.10.1`; PC-B `192.168.20.10/24`, gateway `192.168.20.1`. On R1 CLI:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.10.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 192.168.20.1 255.255.255.0
 no shutdown
 exit
end
show ip interface brief
show ip route
```

At PC-A's command prompt run `ipconfig`, `arp -a`, `ping 192.168.10.1`, `ping 192.168.20.10`, then `arp -a` again. Look for the gateway's local IPv4-to-MAC entry; because PC-B is remote, PC-A normally uses the gateway MAC rather than ARPing for PC-B's MAC. The router resolves PC-B's MAC for the next LAN; inspect `show ip arp` on R1 if supported. On SW1 and SW2 use `show mac address-table dynamic` to see source MAC/port learning on **each respective** link.

Test ping in both directions and each PC's gateway. Initial ARP or switching convergence can time out a packet; retry. If ARP cache is already populated, a new request may not appear; observe ARP/ICMP events in Simulation mode rather than assuming cache-clear command support. Output/version may differ; this run has not been performed here in Packet Tracer.

## 5. Check your understanding

<details><summary>1. Which address does a switch normally learn from?</summary>

The incoming frame's source MAC and ingress port.
</details>

<details><summary>2. What is the broadcast MAC?</summary>

`ff:ff:ff:ff:ff:ff`.
</details>

<details><summary>3. How are an ARP request and ordinary reply sent?</summary>

The request is typically broadcast and the reply typically unicast to the requester.
</details>

<details><summary>4. Which MAC is needed for the first hop to a remote IPv4 destination?</summary>

Normally the MAC of the default gateway's local interface.
</details>

<details><summary>5. Does IPv6 use ARP?</summary>

No; IPv6 uses Neighbor Discovery.
</details>

[← Previous lesson](02-osi-tcp-ip.md) · [Course index](../README.md) · [Next lesson →](04-real-hardware-cabling.md)
