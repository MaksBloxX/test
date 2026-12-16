Language: [বাংলায় পড়ুন](../../../course/01-foundations/02-osi-tcp-ip.md) | **English**

# 02. OSI, TCP/IP and the Journey of Data

**Module:** 01 — Networking Foundations  
**Time:** About 90 minutes  
**Prerequisites:** [01. Network basics and topologies](01-network-basics-topologies.md)  
**Lab:** Build it yourself in Packet Tracer; no separate `.pkt` is supplied for this lesson.

## Learning objectives

- Explain the seven OSI layers and their relationship to the TCP/IP model.
- Understand encapsulation, PDUs and how frames change at each hop.
- Describe a request's path using DNS, ARP, IP, TCP/UDP and HTTP.
- Verify communication using Packet Tracer Simulation mode and basic `show` and `ping` commands.

## 1. Why use layers?

A network performs many jobs at once, from application services and addressing to electrical or radio signals. Layer models separate these jobs for discussion and troubleshooting. **OSI** is a conceptual seven-layer reference model; **TCP/IP** describes the internet protocol suite and its common layering. Real protocols do not always fit neatly into a single layer.

| OSI | Purpose and example | Common four-layer TCP/IP model |
| --- | --- | --- |
| 7 Application | Application network services; HTTP, DNS | Application |
| 6 Presentation | Representation, encoding, compression and encryption concepts | Application |
| 5 Session | Concepts for managing communication sessions | Application |
| 4 Transport | Process-to-process delivery, TCP/UDP ports | Transport |
| 3 Network | IP addressing and packet routing | Internet |
| 2 Data Link | Local frames, MAC addresses and error detection | Network access |
| 1 Physical | Signals carrying bits over a medium | Network access |

In implementations the boundaries between layers 5–7 often blur. TLS, for example, can be discussed alongside presentation for teaching, but should not be treated as confined to OSI layer 6 in every case.

## 2. Encapsulation and PDUs

When sending, protocols add information or headers; the receiver examines and removes them in turn. A **PDU** (protocol data unit) is a unit exchanged at a layer.

```text
Application      data
Transport        [ TCP/UDP header | data ]               segment / datagram
Network          [ IP header | transport PDU ]           packet
Data Link        [ Ethernet header | IP packet | FCS ]   frame
Physical         010101...                               bits / signals
```

This is simplified: protocols and media can add other headers, trailers or segmentation. Ethernet's FCS helps detect frame errors; it does not by itself recover lost data. When forwarding to another link, a router removes the old frame and creates a new frame for that link. The IP packet generally remains addressed to its destination, although TTL decreases and mechanisms such as NAT can change IP addresses.

## 3. Each layer at a glance

**Physical:** Copper carries electrical signals, fibre carries light and wireless uses radio. Do not assume a bit is always simply “1 = high voltage”; encoding and modulation vary by technology. Bit rate and symbol rate are not the same. Cable, connectors, distance, interference and speed/duplex mismatches can cause problems. A link light does not prove IP or an application works.

**Data Link:** An Ethernet frame has source and destination MAC addresses. A switch learns the source MAC and ingress port to forward frames; VLANs can create separate Layer 2 domains on one switch. IPv4 ARP finds the MAC of a local next-hop IP. For the same subnet that is the destination host's MAC; for a remote subnet it is normally the gateway's MAC. IPv6 uses Neighbor Discovery, not ARP.

**Network:** IP addresses and prefixes identify networks. Routers choose a next hop based on destination IP and their routing tables. The default gateway is the host's next step to another network, not the destination server itself. NAT can translate addresses.

**Transport:** Port numbers distinguish application processes on a host. TCP is connection-oriented and uses sequencing, acknowledgments, retransmission and flow control; congestion control helps manage network load. UDP is connectionless and does not itself provide TCP-like reliability. TCP starts a connection in three steps: SYN → SYN-ACK → ACK. MTU limits packet size on a link; MSS relates to the limit on the data portion of a TCP segment.

**Session, Presentation and Application:** Session discusses the continuity of communication; a TCP connection, an application login session and a browser cookie are not the same. Presentation discussions include UTF-8 encoding, compression and encryption. TLS protects data in HTTPS, but does not conceal all metadata. Application-layer work includes HTTP requests/responses and DNS queries.

## 4. Browser to server: an example

```text
Browser -> DNS resolver -> destination IP
        -> local next-hop MAC (ARP, if needed)
        -> switch -> gateway/router -> network -> server
        <- response, return path and new frames on local links
```

1. A browser may use its cache or DNS to find a domain's IP. DNS commonly uses UDP/53, but can also use TCP/53. Cached answers or existing connections mean not every step happens on every request.
2. For a remote destination, the host uses its subnet mask to recognize this and chooses the default gateway. IPv4 ARP can find the gateway's local MAC.
3. In a typical TCP-based HTTPS example, an HTTP request follows TCP connection establishment and TLS negotiation. However, HTTP/3 uses **QUIC over UDP**; do not describe it as a TCP handshake.
4. Each router forwards based on destination IP and creates a new frame for the next link. A return route is required for the server's response. The browser may make further requests for CSS, scripts or images as well as HTML.

## 5. Packet Tracer lab: follow a request

**Topology:** One PC, one 2960 switch and one Server on the same local network. DNS and HTTP run on the same server. This does not assume real internet or TLS behavior.

```text
PC0 Fa0 ---- Fa0/1 SW1 Fa0/2 ---- Fa0 Server0
192.168.10.10/24                  192.168.10.20/24
```

1. Connect the devices with copper straight-through cables. On PC0 under **Desktop → IP Configuration**, set IP `192.168.10.10`, mask `255.255.255.0` and DNS `192.168.10.20`. Set Server0 IP to `192.168.10.20` with the same mask. This local-only lab does not need a gateway.
2. Under Server0 **Services → DNS**, enable DNS and add an A record for `lab.example.test` pointing to `192.168.10.20`. Check that **Services → HTTP** is enabled.
3. Run `ipconfig` and `ping 192.168.10.20` in PC0's command prompt, then open `http://lab.example.test` in its browser. This is HTTP, not HTTPS.
4. In Simulation mode, filter DNS, ARP, TCP and HTTP and issue a new request. Use **Capture/Forward** to inspect events. If cache or an existing connection prevents some events from appearing, reset the scenario or clear the cache and retry.
5. Run these verification commands on the switch CLI:

```text
Switch> enable
Switch# show interfaces status
Switch# show mac address-table dynamic
```

Check connected ports and dynamic MAC entries. Expect `ipconfig` on the PC to show the address/mask/DNS, ping to receive replies and the browser to display the server page; initial ping packets can time out during ARP. Output and simulator support can vary by Packet Tracer version.

### If something fails

- **Link down:** Check cable, ports and device status; allow time for the link to come up.
- **IP ping fails:** Check both hosts' addresses and masks, switch ports and VLANs.
- **IP works but the name does not:** Check the PC's DNS address, server DNS service and A record.
- **Name resolves but the page does not load:** Check server HTTP service, IP reachability and the browser URL. Do not add a router or gateway to solve problems in this same-subnet lab.

## Additional lab: diagnose one browser problem by layer

Bring up the PC–switch–Server0 topology above and save a separate `.pkt` copy. First record actual baseline PC0 ping to the server IP, `http://192.168.10.20` and `http://lab.example.test`. Introduce the two faults **one at a time**, only in the isolated lab, and restore after each.

| Fault | Test | Possible explanation |
| --- | --- | --- |
| Temporarily set PC0 DNS server IP incorrectly or blank | Open IP URL and name URL separately; inspect client DNS and Server0 A record | If the IP URL works but the name fails, investigate DNS path/configuration separately. |
| Keep DNS correct; turn Server0 → Services → HTTP Off | Retest IP and name URLs; inspect DNS service/A record and HTTP toggle | Name resolution may work while the application service is down. |

After the first fault restore PC DNS `192.168.10.20` and retest the name URL; after the second turn HTTP On and retest both URLs. Cache or old browser connections may affect results; use a fresh request and inspect DNS/TCP/HTTP events in Simulation mode. Failed ping does not necessarily prove HTTP fails because ICMP may be filtered. A symptom at one layer alone does not prove root cause; record source, change, expected versus actual and recovery. Packet Tracer has not been run here.

## 6. Check your understanding

<details><summary>1. Do OSI and TCP/IP use the same number of layers?</summary>

No. OSI has seven; a common TCP/IP description uses four.
</details>

<details><summary>2. Whose MAC is the destination in the Ethernet frame for a server on another subnet?</summary>

On the first local hop it is normally the default gateway's MAC; the destination IP remains the server's.
</details>

<details><summary>3. Does DNS only use UDP?</summary>

No. DNS commonly uses UDP/53 but can also use TCP/53.
</details>

<details><summary>4. Does a lit link light guarantee HTTP is working?</summary>

No. It indicates physical/link status; IP, DNS and the service must be checked separately.
</details>

<details><summary>5. Does every HTTPS request always start a new TCP handshake?</summary>

No. An existing connection can be reused; HTTP/3 uses QUIC over UDP.
</details>

[← Previous lesson](01-network-basics-topologies.md) · [Course index](../README.md) · [Next lesson →](03-mac-ethernet-arp.md)
