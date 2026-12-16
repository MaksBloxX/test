Language: [বাংলায় পড়ুন](../../../course/02-ipv4-subnetting/05-ipv4-addressing.md) | **English**

# 05. IPv4 Addressing

**Module:** 02 — IPv4 and Subnetting  
**Time:** About 70 minutes  
**Prerequisites:** [Real hardware and cabling](../01-foundations/04-real-hardware-cabling.md)  
**Lab:** Build the topology below in Packet Tracer.

## Learning objectives

- Explain IPv4 addresses, subnet masks and prefixes.
- Identify network, host and broadcast addresses.
- Distinguish private, public and special-purpose IPv4 addresses.
- Verify communication within and between subnets.

## 1. IPv4 and the subnet mask

An IPv4 address is a 32-bit logical address, usually written as four decimal octets, such as `192.168.10.25`. Each octet ranges from 0 to 255. The IP alone does not specify the network boundary: a **subnet mask** or prefix length separates the network and host portions. `/24` means the first 24 mask bits are 1, or `255.255.255.0`.

```text
IP      192.168.10.25       11000000.10101000.00001010.00011001
Mask    255.255.255.0       11111111.11111111.11111111.00000000
Network 192.168.10.0        11000000.10101000.00001010.00000000
```

A bitwise AND of the address and mask gives the network address. In this `/24`, the network is `192.168.10.0`, broadcast is `192.168.10.255`, and the conventional usable range is `.1–.254`. Network and broadcast addresses are not assigned to ordinary hosts; special uses of `/31` for point-to-point links and `/32` for host routes are explained in the next lesson.

## 2. Same subnet or another subnet?

A host uses its mask to decide if a destination is local. On the same subnet, IPv4 ARP finds the destination's MAC and sends on the local link. On another subnet, the host normally sends the frame to its own subnet's default-gateway MAC; the IP destination remains the remote host. Bidirectional communication can fail without a gateway and return route.

```text
192.168.10.10/24 -- SW1 -- R1 -- SW2 -- 192.168.20.10/24
                      .1  .1
         192.168.10.1       192.168.20.1
```

## 3. Private, public and special addresses

The RFC 1918 private ranges are `10.0.0.0/8`, `172.16.0.0/12` (172.16–172.31), and `192.168.0.0/16`. They are not directly globally routable on the public internet; NAT is often used for internet access. Not all non-private addresses are ordinary public unicast: special-purpose ranges also exist.

| Example | Use |
| --- | --- |
| `127.0.0.0/8` | Loopback; for example `127.0.0.1` tests the local TCP/IP stack. |
| `169.254.0.0/16` | IPv4 link-local; some hosts assign it automatically if DHCP fails. |
| `0.0.0.0` | Unspecified address; `0.0.0.0/0` separately denotes a default-route prefix. |
| `255.255.255.255` | Limited broadcast, generally confined to the local link. |
| `224.0.0.0/4` | IPv4 multicast range. |

## 4. Packet Tracer lab

Use two PCs, one 2960 switch and one router. Connect PC0 → switch Fa0/1, PC1 → Fa0/2 and router G0/0 → switch Fa0/24. Match the interface name to your router model.

| Device | IP / mask | Gateway |
| --- | --- | --- |
| PC0 | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| PC1 | `192.168.10.20 / 255.255.255.0` | `192.168.10.1` |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | Not applicable |

Configure addresses under each PC's Desktop → IP Configuration, then in the router CLI:

```text
Router> enable
Router# configure terminal
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# ip address 192.168.10.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# end
Router# show ip interface brief
```

From PC0's command prompt, run `ipconfig`, `ping 192.168.10.20` and `ping 192.168.10.1`. Expect the interface to be `up/up` and pings to reply; the first packet may time out during ARP. Temporarily changing PC1 to `192.168.20.20/24` prevents communication between these subnets without appropriate router interfaces/routing, even on the same switch. Restore its original address afterwards.

**If it fails:** Check duplicate IPs, masks, PC gateways, cables and router `no shutdown`. Successful local ping does not prove internet connectivity.

## Additional lab: why can local ping work with a wrong gateway?

Create a **separate two-subnet project** from the previous lab: PC0 `192.168.10.10/24` → SW1 → R1 G0/0 `192.168.10.1/24`; R1 G0/1 `192.168.20.1/24` → SW2 → PC1 `192.168.20.10/24`. Add local PC2 `192.168.10.20/24` on SW1. Set PC1 gateway `192.168.20.1`, PC2 gateway `192.168.10.1`; intentionally set PC0's wrong gateway to `192.168.10.254` initially and do not put a gateway at that address.

On R1 CLI, match port names to your model:

```text
enable
configure terminal
interface gigabitEthernet 0/0
 ip address 192.168.10.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 192.168.20.1 255.255.255.0
 no shutdown
end
show ip interface brief
show ip route
```

From PC0 run `ipconfig`, `ping 192.168.10.20`, `ping 192.168.10.1`, `ping 192.168.20.10`. The first two local destinations may work using direct ARP; the third is remote and is expected to fail due to the wrong gateway. If both subnets are connected on R1, this topology needs no static route. Change PC0 gateway to `192.168.10.1` and retest remote ping in both directions. Retry an initial ARP timeout and verify PC1's return gateway too. This is an isolated lab only; Packet Tracer has not been run here.

## 5. Quiz

<details><summary>1. How many bits are in an IPv4 address?</summary>

32 bits.
</details>
<details><summary>2. What is the /24 mask?</summary>

`255.255.255.0`.
</details>
<details><summary>3. Is 172.31.4.5 RFC 1918 private?</summary>

Yes, it falls within `172.16.0.0/12`.
</details>
<details><summary>4. What is the conventional broadcast of 192.168.10.0/24?</summary>

`192.168.10.255`.
</details>
<details><summary>5. To whose MAC does a local frame normally go for a remote destination?</summary>

The MAC of the default gateway's local interface.
</details>

[← Previous lesson](../01-foundations/04-real-hardware-cabling.md) · [Course index](../README.md) · [Next lesson →](06-subnetting-basics.md)
