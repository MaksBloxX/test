Language: [বাংলায় পড়ুন](../../../course/03-cli-core-services/10-dns-http-server.md) | **English**

# 10. DNS and HTTP Server

**Module:** 03 — Cisco CLI and Core Services  
**Time:** About 90 minutes  
**Prerequisites:** [DHCP and DORA](09-dhcp-dora.md)  
**Lab file:** [DNS and HTTP `.pkt`](../../../labs/pkt/labs/lesson-04-dns-http-server.pkt); alternatively build the topology below.

## Learning objectives

- Explain the distinct roles of DHCP, DNS and HTTP.
- Configure DNS A records and HTTP services in Packet Tracer.
- Verify services using both IP addresses and domain names.
- Test records and pages on multiple servers.
- Distinguish name-resolution issues from web-service problems.

## 1. DHCP, DNS and HTTP together

**DHCP** gives a client IP configuration; **DNS** helps find an IP address for a name; **HTTP** carries requests and responses between a client and web server. Receiving a DNS server address from DHCP does not itself create DNS records or a web service.

```text
PC -- DHCP --> IP, mask, gateway, DNS address
PC -- DNS  --> lab.example.test = 192.168.10.10
PC -- HTTP --> 192.168.10.10 --> web page
```

DNS commonly uses UDP port 53 and can also use TCP port 53. HTTP normally uses TCP port 80. HTTPS usually uses TLS on port 443; this lab uses HTTP, so do not assume encrypted HTTPS. Cached answers or existing connections can mean not every packet appears every time.

## 2. Topology and plan

Use a router, one 2960 switch, two PCs and two Packet Tracer servers. Connect router G0/0 and all end devices to the switch with copper straight-through cables. Both servers are on the same subnet; the router supplies DHCP and the gateway.

```text
                   R1 G0/0 .1 (DHCP)
                             |
                            SW1
               +-------------+-------------+
            PC0, PC1      Server0 .10   Server1 .11
             DHCP         DNS + HTTP       HTTP
```

All addresses are in `192.168.10.0/24`. Router G0/0 is `192.168.10.1`; Server0 is `192.168.10.10`; Server1 is `192.168.10.11`; the mask is `255.255.255.0` and server gateway is `192.168.10.1`. PCs use DHCP. If a server DNS setting is needed, use `192.168.10.10`.

| DNS record | Address | Purpose |
| --- | --- | --- |
| `lab.example.test` | `192.168.10.10` | Server0's page |
| `office.example.test` | `192.168.10.11` | Server1's page |

The `.test` names are examples only; no public DNS records are implied.

## 3. Configure router and DHCP

Enter `no` if the router CLI presents an initial dialog. Match the interface name to your model and run:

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
end
copy running-config startup-config
```

The exclusion prevents DHCP from allocating the gateway and static server addresses. You still need to assign the excluded addresses on the servers. Accept the default filename when prompted to save.

## 4. Configure DNS and web servers

1. Under Server0 → **Desktop → IP Configuration**, set static IP `192.168.10.10`, mask `255.255.255.0`, gateway `192.168.10.1`. Configure Server1 similarly with IP `192.168.10.11`.
2. Under Server0 → **Services → DNS**, turn the service **On** and add A records for the two table entries. Both DNS records live on Server0, but the second page is served by Server1.
3. Turn **Services → HTTP** **On** on both servers. Put different text in each `index.html` and save it, so you can distinguish the responding server. GUI control names can vary by simulator version.
4. On PC0 and PC1, select **Desktop → IP Configuration → DHCP**. Verify each received IP, mask, gateway and DNS `192.168.10.10`.

Multiple DNS names can point to one IP, but adding records does not automatically configure distinct websites or virtual hosting. Verify Packet Tracer HTTP service capabilities for your version.

## 5. Verification and packet flow

On the router in privileged EXEC:

```text
show ip interface brief
show ip dhcp pool
show ip dhcp binding
```

Expect G0/0 `up/up` and DHCP bindings for both PCs. On the PC0 command prompt:

```text
ipconfig /all
ping 192.168.10.10
ping 192.168.10.11
```

If `ipconfig /all` is unsupported, use `ipconfig`; an initial ping packet may time out during ARP. Open `http://192.168.10.10`, then `http://lab.example.test` and `http://office.example.test` in the PC browser. Expect the distinct Server0 and Server1 pages. Test from PC1 as well.

In Simulation mode, filter DHCP, DNS, ARP, TCP and HTTP and use **Capture/Forward** to observe DHCP configuration → DNS query/response → HTTP request/response to the server IP. Cached DNS or an existing connection can prevent some steps from repeating. Simulator support and output vary by version.

## 6. Troubleshooting

- **No DHCP address:** Check link, router interface `no shutdown`, pool network and bindings.
- **Server IP does not ping:** Check static IP/mask, cable and switch port. Do not assume a gateway failure caused a same-subnet local ping failure.
- **IP page works but name does not:** Check client DNS address, Server0 DNS service and A record name/address. A typo can cause “Host Name Unresolved”.
- **Name resolves but page does not load:** Check the record's destination IP, HTTP service and `index.html` on the relevant server. DNS and web servers need not be the same device.
- **IP conflict:** Check DHCP exclusions and make sure both server static addresses are distinct.

## Multiple-website lab: two servers and DNS troubleshooting

This is an **alternative address plan** to the preceding lab; use a new isolated Packet Tracer project. It reconstructs the two-server scenario from the original [DNS/HTTP lab](../../lessons/04-dns-http-server.md). The names below are only for local simulator DNS tests; they do not imply real domain ownership or Internet service.

```text
PC0/PC1 -- SW1 -- R1 G0/0 (DHCP + gateway 192.168.1.1)
             |-- Server0 192.168.1.100 (DNS + office HTTP)
             `-- Server1 192.168.1.99  (coffee HTTP)
```

| Device | IP / mask | Gateway | DNS |
| --- | --- | --- | --- |
| R1 G0/0 | `192.168.1.1 / 255.255.255.0` | — | — |
| Server0 | `192.168.1.100 / 255.255.255.0` static | `192.168.1.1` | `192.168.1.100` |
| Server1 | `192.168.1.99 / 255.255.255.0` static | `192.168.1.1` | `192.168.1.100` |
| PC0 and PC1 | DHCP | `192.168.1.1` | `192.168.1.100` |

Connect R1, both PCs and both servers to a switch; match cables and ports to the model. This **R1 CLI** is for a new lab; do not run it blindly over the previous address plan:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.1.1 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.1.1 192.168.1.10
ip dhcp excluded-address 192.168.1.99 192.168.1.100
ip dhcp pool OFFICE
 network 192.168.1.0 255.255.255.0
 default-router 192.168.1.1
 dns-server 192.168.1.100
 exit
end
copy running-config startup-config
show ip interface brief
show ip dhcp binding
show ip dhcp pool
```

Accept the default filename at the save prompt. Exclusions keep the static gateway and server addresses out of dynamic leases; plan any other static IPs too. Set the table values under each server's **Desktop → IP Configuration**. On Server0 turn **Services → DNS → On** and add these A records. On both Server0 and Server1 independently turn **Services → HTTP → On**, with different lab headings in their respective `index.html` pages.

| Name in Server0 DNS | Type | Address |
| --- | --- | --- |
| `www.office.local` | A | `192.168.1.100` |
| `www.coffee.xyz` | A | `192.168.1.99` |

On both PCs select **Desktop → IP Configuration → DHCP**. Verify IP/mask/gateway and DNS `192.168.1.100` with `ipconfig` or, where supported, `ipconfig /all`; after changing the DHCP pool a client lease may need renewal. From a PC run `ping 192.168.1.100` and `ping 192.168.1.99`. In a browser test `http://192.168.1.100` and `http://192.168.1.99` first, then `http://www.office.local` and `http://www.coffee.xyz`. Expect different headings from the two servers; record actual results.

**For Host Name Unresolved:** check name spelling, PC DNS IP, Server0 static IP and DNS service On, correct A-record address and the client–DNS path. If the page works by IP but not name, investigate DNS/configuration separately. If neither works, inspect links, server IP and HTTP service; ICMP may be filtered, so ping failure alone does not prove HTTP failure. Even with working DNS, the page will not load if the target server's HTTP is off.

**Multiple names on one IP:** optionally add `www.shop.xyz` → `192.168.1.100` to Server0 DNS and test both names against that server. This simple Packet Tracer server setup may display the same default `index.html`; DNS A records do not themselves create separate websites. Real web servers can use hostname-based virtual hosting to serve distinct sites from one IP, so this is not a universal limitation. No results here have been run and confirmed in the simulator.

## 7. Quiz

<details><summary>1. How do DNS and DHCP differ?</summary>

DHCP supplies IP configuration; DNS helps find addresses for names.
</details>
<details><summary>2. What does an A record normally identify?</summary>

An IPv4 address for a name.
</details>
<details><summary>3. Do two DNS names for the same IP guarantee two separate websites?</summary>

No; server configuration and simulator support for serving distinct content must be checked separately.
</details>
<details><summary>4. If `http://192.168.10.10` works but the name does not, what should you check first?</summary>

The client's DNS address, DNS service and correct A record.
</details>
<details><summary>5. Does this HTTP lab demonstrate TLS encryption?</summary>

No; it uses HTTP, not HTTPS/TLS.
</details>

[← Previous lesson](09-dhcp-dora.md) · [Course index](../README.md) · [Next lesson →](11-ftp-email-shared-printer.md)
