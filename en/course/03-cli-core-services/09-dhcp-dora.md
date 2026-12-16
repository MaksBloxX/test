Language: [বাংলায় পড়ুন](../../../course/03-cli-core-services/09-dhcp-dora.md) | **English**

# 09. DHCP and DORA

**Module:** 03 — Cisco CLI and Core Services  
**Time:** About 75 minutes  
**Prerequisites:** [Router CLI and the first LAN lab](08-router-cli-basics.md)  
**Lab file:** [DHCP `.pkt`](../../../labs/pkt/labs/lesson-03-dhcp.pkt); alternatively build the topology below.

## Learning objectives

- Explain why DHCP is used and define leases, pools and exclusions.
- Understand DORA and the roles of gateway and DNS options in DHCP.
- Create a router DHCP pool and supply addresses to clients.
- Verify bindings, interface status, ping and client configuration.
- Understand relay for a DHCP server on another subnet.

## 1. What is DHCP?

**Dynamic Host Configuration Protocol (DHCP)** can supply an IPv4 address and subnet mask to a client for a specified time. Depending on pool configuration, it can also supply a default gateway, DNS server and lease time. This avoids entering a separate address on every PC. A client normally asks to renew a **lease** before it expires; the same address is not guaranteed forever.

A **pool** is the server's address and option configuration. An **exclusion** prevents DHCP from allocating selected addresses, such as a router gateway or statically addressed server. Excluding an address does not configure it on a device. IPv4 DHCP commonly uses UDP port 67 on the server and UDP port 68 on the client.

## 2. DORA: the four main steps

```text
Client                        DHCP server
  |---- Discover ----------------->|  find available servers
  |<--- Offer ---------------------|  propose an address
  |---- Request ------------------>|  request the offered lease
  |<--- Acknowledgment (ACK) ------|  confirm the lease
```

A client without an address normally broadcasts its initial Discover. Offer and ACK delivery may be broadcast or unicast depending on circumstances and client flags. When multiple servers offer, a client normally selects one and sends a Request. A server can send DHCPNAK to reject a request; renewal does not always repeat the entire DORA exchange.

## 3. Lab: use a router as DHCP server

Use a Cisco 1941 router, a 2960 switch and two PCs. Router interface names may vary by model. Connect router G0/0 → switch G0/1, PC0 → Fa0/1 and PC1 → Fa0/2 using copper straight-through cables.

```text
                    R1 G0/0: 192.168.10.1/24
                     DHCP pool: OFFICE
                              |
                             SW1
                           /     \
                        PC0       PC1
                       DHCP      DHCP
```

| Setting | Value |
| --- | --- |
| Subnet | `192.168.10.0/24` |
| Router gateway | `192.168.10.1` |
| DHCP exclusions | `192.168.10.1`–`192.168.10.20` |
| DNS option | `192.168.10.10` — example; this lab does not build a DNS server |
| Lease | 1 day |

### Router configuration

In the router CLI, enter `no` if the initial dialog appears. From user EXEC run the following; prompts are not part of the commands. First match the interface name to your topology.

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
no shutdown
exit
ip dhcp excluded-address 192.168.10.1 192.168.10.20
ip dhcp pool OFFICE
network 192.168.10.0 255.255.255.0
default-router 192.168.10.1
dns-server 192.168.10.10
lease 1
end
copy running-config startup-config
```

`network` specifies the pool subnet; `default-router` supplies the client gateway option and `dns-server` supplies the DNS option. Distributing a DNS address does not start a DNS service. For name resolution, configure a separate DNS server at that address; DNS is covered in the next lesson. Accept the default filename when prompted to save.

### Client configuration and verification

1. Select **Desktop → IP Configuration → DHCP** on each PC. Wait for the link to come up and an address to be assigned.
2. On PC0 under **Desktop → Command Prompt**, run:

```text
ipconfig /all
ping 192.168.10.1
```

If the simulator version does not support `ipconfig /all`, use `ipconfig`. Expect `192.168.10.21` or another available usable address after it, mask `255.255.255.0`, gateway `192.168.10.1`, and the configured DNS option. Which PC gets `.21` is not guaranteed. An initial ping packet can time out during ARP.
3. Check from the router's privileged EXEC mode:

```text
show ip interface brief
show ip dhcp pool
show ip dhcp binding
show ip dhcp server statistics
```

Look for G0/0 `up/up`, OFFICE pool utilization and client bindings. Exact output and command support vary by device/version. In Simulation mode, filter DHCP and use **Capture/Forward** to observe Discover, Offer, Request and ACK; an existing lease may require a reset/renewal before a fresh exchange appears.

## 4. DHCP server on another subnet: relay

An initial DHCP Discover broadcast normally does not cross a router. If the server is on another subnet, DHCP relay can be configured with `ip helper-address <server-ip>` on the client-facing router interface. The remote server must have a suitable pool for the client subnet, and the router and server need correct forward and return routes. This is an example for a separate topology; the local-server lab above does not need a helper.

```text
! Example only: on the client LAN gateway interface, not the lab above
interface gigabitEthernet 0/0
ip helper-address 192.168.20.10
```

On IOS, `ip helper-address` can relay other UDP broadcasts by default as well as DHCP; consider security and device documentation on a real network.

### Hands-on relay lab: DHCP server on another subnet

This is a **separate topology** from the local-DHCP lab above. Use two 1941 routers, one switch and PC0. Connect R1 G0/0 → switch → PC0; R1 G0/1 → R2 G0/0. Check ports and cables for your model. R2 is the DHCP server here; this is not the first lab's router pool.

```text
PC0 (DHCP) -- SW1 -- R1 G0/0 .1      R1 G0/1 .1 ---- .2 R2 G0/0
                     192.168.10.0/24      192.168.20.0/24       DHCP pool: 192.168.10.0/24
```

| Device | Interface / address | Role |
| --- | --- | --- |
| PC0 | DHCP | Obtains a lease from `192.168.10.0/24` |
| R1 | G0/0 `192.168.10.1/24` | Client gateway and relay |
| R1 | G0/1 `192.168.20.1/24` | Direct connection toward R2 |
| R2 | G0/0 `192.168.20.2/24` | Remote DHCP server and return route |

First configure helper on the client-facing interface from **R1 CLI**:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.10.1 255.255.255.0
 ip helper-address 192.168.20.2
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 192.168.20.1 255.255.255.0
 no shutdown
 exit
end
show ip interface brief
ping 192.168.20.2
```

Then configure the remote client-subnet pool and return route toward R1 on **R2 CLI**:

```text
enable
configure terminal
hostname R2
interface gigabitEthernet 0/0
 ip address 192.168.20.2 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.10.1 192.168.10.20
ip dhcp pool REMOTE
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 exit
ip route 192.168.10.0 255.255.255.0 192.168.20.1
end
show ip interface brief
show ip route
show ip dhcp pool
```

R1's first ping can fail while R2 is not yet configured; repeat it after configuring R2. On PC0 select **Desktop → IP Configuration → DHCP**, then run `ipconfig` in Command Prompt. Expect a lease in `192.168.10.0/24` outside `.1–.20`, with gateway `192.168.10.1`. Do not assume a specific lease number; it can vary with prior leases or simulator version. Inspect `show ip dhcp binding` and `show ip dhcp pool` on R2 and `show running-config` and `show ip interface brief` on R1. From PC0, ping the gateway and `192.168.20.2`. If successful, save with `copy running-config startup-config` on both routers.

The relay receives the client broadcast request, forwards it to the server and adds information identifying the client-facing subnet; the server selects a lease from that subnet's pool. Without R2's return route the reply may lack a path back to the relay interface. If no lease arrives, check link/VLAN, helper placement on the **client-facing** interface, R2 pool network, exclusions, return route and DHCP service. A PC `169.254.x.x` address can indicate DHCP failure, but is not by itself a root cause. Retry discovery if the link/STP was still converging. This lab has not been run here in Packet Tracer.

## 5. Troubleshooting

- **No address:** Check DHCP is selected on the PC, the link is up, router interface has `no shutdown`, pool network/mask are correct and addresses remain available.
- **169.254.x.x appears:** This is not a DHCP lease; some clients use an IPv4 link-local address when DHCP fails. Check server, cable and VLAN.
- **Wrong gateway or DNS:** Inspect pool `default-router` and `dns-server`; the client may need to renew its lease after changes.
- **No lease from another subnet:** Check relay, server IP, server pool and routing in both directions.
- **IP ping works but names do not:** Check whether the DNS address supplied by DHCP actually has a DNS service and record.

## 6. Quiz

<details><summary>1. What does DORA stand for?</summary>

Discover, Offer, Request, Acknowledgment.
</details>
<details><summary>2. Does a DHCP exclusion configure an IP on the router interface?</summary>

No; it prevents pool allocation of that address. The interface must be configured separately.
</details>
<details><summary>3. Which IOS pool command supplies the client's gateway?</summary>

`default-router`.
</details>
<details><summary>4. Which router command displays client leases?</summary>

`show ip dhcp binding`.
</details>
<details><summary>5. What might be needed if the DHCP server is on another subnet?</summary>

DHCP relay on the client-facing interface, such as `ip helper-address`, plus a correct pool and routing.
</details>

[← Previous lesson](08-router-cli-basics.md) · [Course index](../README.md) · [Next lesson →](10-dns-http-server.md)
