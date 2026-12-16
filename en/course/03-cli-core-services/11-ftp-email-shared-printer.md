Language: [বাংলায় পড়ুন](../../../course/03-cli-core-services/11-ftp-email-shared-printer.md) | **English**

# 11. FTP, Email and Shared Printers

**Module:** 03 — Cisco CLI and Core Services  
**Time:** About 120 minutes  
**Prerequisites:** [DNS and HTTP Server](10-dns-http-server.md)  
**Lab files:** [FTP](../../../labs/pkt/practice/FTP-Server.pkt) · [Email](../../../labs/pkt/practice/Email-Server.pkt) · [Printer](../../../labs/pkt/practice/office-shared-printer-network.pkt). Alternatively build the combined lab below; the supplied files may use different address plans.

## Learning objectives

- Distinguish FTP, SMTP, POP3 and network-printer roles.
- Connect two subnets through a router.
- Test FTP upload/download and email send/receive.
- Avoid address conflicts between DHCP clients and a static printer.
- Verify connectivity and application services separately.

## 1. What do these services do?

**FTP** uploads and downloads files between a client and server. Its control connection normally uses TCP 21; the data connection's port depends on active/passive mode. Ordinary FTP can transmit usernames, passwords and data without encryption: use approved secure alternatives for sensitive information on real networks.

**SMTP** is used to send mail; in this simulator lab we send from a client to a server. **POP3** lets a client retrieve mail from a mailbox. Well-known plain SMTP/POP3 ports are TCP 25 and 110 respectively; real deployments may use other ports and settings for submission, TLS and authentication.

A **network printer** can have its own network interface and IP. A static IP or suitable DHCP reservation helps keep it findable. Successful ping alone does not prove a real print job, driver or permissions work.

## 2. Combined lab topology

Use one router, two switches, two PCs, one server and one Printer-PT. Connect devices with copper straight-through cables. Keep the two subnets on separate Layer 2 segments. Interface names and GUI controls can vary by simulator model.

```text
PC0 .21 (DHCP) -- SW1 -- R1 G0/0 .1
PC1 .22 (DHCP) --/       R1 G0/1 .1 -- SW2 -- Server .10 (FTP + email)
                              192.168.20.0/24  `-- Printer .20
         192.168.10.0/24
```

| Device | Address / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| R1 G0/1 | `192.168.20.1 / 255.255.255.0` | — |
| PC0, PC1 | DHCP; `.21` or a later available address | `192.168.10.1` |
| Server | `192.168.20.10 / 255.255.255.0` | `192.168.20.1` |
| Printer | `192.168.20.20 / 255.255.255.0` | `192.168.20.1` |

The order in which PCs receive `.21`/`.22` is not guaranteed. DHCP is not providing addresses to the server LAN in this lab; if a DHCP pool is added there later, exclude the static server and printer addresses or plan reservations.

## 3. Router and end-device configuration

Enter `no` if the router CLI presents an initial dialog. Match interface names to the model and run from user EXEC:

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
ip dhcp excluded-address 192.168.10.1 192.168.10.20
ip dhcp pool CLIENTS
network 192.168.10.0 255.255.255.0
default-router 192.168.10.1
end
copy running-config startup-config
```

On both PCs select **Desktop → IP Configuration → DHCP**. On the server, use the same screen to enter static IP, mask and gateway from the table. On Printer-PT, set the gateway under **Config → Settings** and IP/mask under **Config → FastEthernet0**; check that the port is on. GUI names can differ by version.

From router privileged EXEC run `show ip interface brief`, `show ip route` and `show ip dhcp binding`. Expect both interfaces `up/up`, connected routes for both subnets and PC leases. From a PC, first test `ping 192.168.20.10` and `ping 192.168.20.20`; an initial packet may time out during ARP. If ping fails, fix links, IPs, masks and both LAN gateways before configuring services.

## 4. FTP upload and download

1. Turn on Server → **Services → FTP**. Create a test user such as `labuser`; grant only required read, write and list permissions. Choose a lab-only password; do not use real credentials.
2. On PC0 → **Desktop → Text Editor**, save a test file named `notes.txt`. Use `dir` in PC0's command prompt to verify the local file.
3. Run `ftp 192.168.20.10` on PC0 and enter the username/password created in the GUI. At `ftp>`, run `put notes.txt`, then `dir` and `quit`. Check for a successful transfer message and the server file listing.
4. Log in from PC1, run `dir`, `get notes.txt`, `quit`, then use `dir` at PC1's command prompt to inspect the local copy. FTP prompt commands and PC command prompt commands are different.

```text
PC0 -- put notes.txt --> FTP server -- get notes.txt --> PC1
```

If login fails, check FTP service, username/password and permissions. If transfer fails, check the filename and local file, server space/permissions and version-specific command support. A successful ping does not guarantee FTP service or login.

## 5. Email send and receive

1. On the same server under **Services → EMAIL**, turn SMTP and POP3 on. Enter domain `office.example.test` and select **Set**. Add two test accounts, `user0` and `user1`, with lab-only passwords.
2. Under PC0 and PC1 → **Desktop → Email**, enter `user0@office.example.test` and `user1@office.example.test` respectively. On both clients set incoming and outgoing server to `192.168.20.10`; use each account's matching username and password. A DNS record is unnecessary here because the IP is used directly.
3. Compose and send a test mail from PC0 to PC1. On PC1, **Receive** and read the message. Test in the reverse direction too.

```text
PC0 -- SMTP --> server mailbox -- POP3 --> PC1
```

Check address/domain, server IP, username/password, SMTP/POP3 service and routing. Verify the simulator's actual send/receive result; this does not prove real internet mail delivery or security.

## 6. Verify the shared printer

Run `ping 192.168.20.20` from PC0 and PC1 and, if useful, test with **Add Simple PDU** in Simulation mode. Check printer IP, mask, gateway, port status and address conflicts with other devices. This tests network reachability; Packet Tracer may not simulate a complete print queue or driver behavior. A real printer also requires a separate test page using the appropriate driver, protocol and permissions.

## Additional lab 1: FTP on a separate server subnet

This is a **separate project** from the integrated lab above and uses the address plan from the [original FTP scenario](../../Extras/ftp-server-lab.md). Connect R1 G0/0 → SW1 → PC0–PC3; R1 G0/1 → FTP Server. Without the server gateway, replies cannot return to remote PCs.

| Device | Address / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.1.1 / 255.255.255.0` | — |
| R1 G0/1 | `10.10.10.1 / 255.255.255.0` | — |
| FTP Server | `10.10.10.2 / 255.255.255.0` | `10.10.10.1` |
| PC0, PC1, PC2, PC3 | `192.168.1.2`, `.3`, `.4`, `.5` /24 respectively | `192.168.1.1` |

On **R1 CLI**, in your isolated lab:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.1.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 10.10.10.1 255.255.255.0
 no shutdown
 exit
end
copy running-config startup-config
show ip interface brief
show ip route
```

Accept the default filename at the save prompt. Both subnets are directly connected; no static route is needed in this one-router topology. Use **Desktop → IP Configuration → Static** on the server and PCs with the table values. Server → **Services → FTP → On**; create your own lab-only user/password and necessary list/read/write permissions; delete/rename are unnecessary unless testing those actions.

Save `notes.txt` in PC0's Text Editor; from Command Prompt run `dir`, `ping 192.168.1.1`, `ping 10.10.10.2`. Then use `ftp 10.10.10.2` and log in; at the `ftp>` prompt run `dir`, `put notes.txt`, `dir`, `quit`. Log in from PC1 and run `get notes.txt`, `quit`, then `dir` at PC1's command prompt to see the local file. Check the server file list and transfer message too. Spaces in filenames may cause simulator issues, so use simple names. Successful ping does not prove FTP login or transfer. FTP is not encrypted; do not use real credentials.

## Additional lab 2: email send and receive across subnets

This is another **separate project**, using the plan from the [original email scenario](../../Extras/email-server-lab.md). Connect R1 G0/0 → SW1 → PC0; R1 G0/1 → SW2 → PC1 and Email Server. Do not combine it with the previous FTP router address plan.

| Device | Static address / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| R1 G0/1 | `192.168.20.1 / 255.255.255.0` | — |
| PC0 | `192.168.10.3 / 255.255.255.0` | `192.168.10.1` |
| PC1 | `192.168.20.2 / 255.255.255.0` | `192.168.20.1` |
| Email Server | `192.168.20.3 / 255.255.255.0` | `192.168.20.1` |

On R1 use the two-interface configuration from the integrated lab above: G0/0 `192.168.10.1/24`, G0/1 `192.168.20.1/24`, both `no shutdown`. In this variant use the table's static PC addresses, not DHCP. Verify interfaces and connected subnets with `show ip interface brief` and `show ip route`.

Server → **Services → EMAIL**: turn SMTP and POP3 On, enter domain `university.com` and press **Set**, create `pc0` and `pc1` lab-only accounts. The name is for simulator testing, not a claim of real domain ownership or mail delivery. In PC0 → **Desktop → Email** set address `pc0@university.com`, username `pc0`, incoming/outgoing server `192.168.20.3` and your corresponding lab password; on PC1 use `pc1@university.com`, username `pc1` and the same server. Using the IP directly does not require a DNS record.

**Send** mail from PC0 to PC1; on PC1 press **Receive** and inspect subject/body in the inbox. Test the reverse direction too. First check reachability with `ping 192.168.20.3`, then inspect SMTP and POP3 services, domain Set, accounts, client passwords and server gateway. Pressing Send or pinging the server does not prove delivery to the recipient inbox. Do not assume SMTP/POP3 lab transport is encrypted.

GUI and command support vary by simulator version; neither lab has been run and confirmed here in Packet Tracer.

## Additional lab: DHCP office and static network printer

This is a **separate project** from the integrated topology above, using the address plan from the [original printer scenario](../../Extras/office-shared-printer-lab.md). Use a 1941 router, 2960 switch, three PCs and Printer-PT; connect all devices to the switch. R1 G0/0 is `192.168.1.1/24`, printer `192.168.1.10/24` gateway `192.168.1.1`; PC0–PC2 use DHCP.

**R1 CLI:**

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.1.1 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.1.1 192.168.1.10
ip dhcp pool OFFICE_LAN
 network 192.168.1.0 255.255.255.0
 default-router 192.168.1.1
 exit
end
copy running-config startup-config
show ip interface brief
show ip dhcp binding
```

Accept the default filename at the save prompt. Under Printer → **Config → Settings** set gateway `192.168.1.1`; under **Config → FastEthernet0** set port On and static IP `192.168.1.10`, mask `255.255.255.0`. On all three PCs select **Desktop → IP Configuration → DHCP**; expect an available address `.11` or later, but no specific lease number is guaranteed for a specific PC. Exclusion keeps the static printer IP out of dynamic allocation; resolve any existing duplicate lease separately.

On each PC run `ipconfig`, `ping 192.168.1.10` and `arp -a`; retry an initial ARP timeout. Packet Tracer **Add Simple PDU** can also test PC → printer ICMP. Check port status/cable, subnet masks, duplicate IPs and lease bindings. Direct same-subnet communication does not require a gateway, but the printer needs an appropriate gateway to reply to another subnet. A correct DHCP reservation is an alternative to a static IP. Ping/PDU demonstrates reachability only—not a real print queue, driver, permissions or successful print job. This new run has not been performed here in Packet Tracer.

## 7. Quiz

<details><summary>1. What do `put` and `get` do in FTP?</summary>

`put` uploads from the client; `get` downloads from the server.
</details>
<details><summary>2. Does ordinary FTP securely encrypt the password?</summary>

No; do not assume ordinary FTP is encrypted.
</details>
<details><summary>3. What are SMTP and POP3 used for in this lab?</summary>

SMTP sends mail; POP3 retrieves it from the mailbox.
</details>
<details><summary>4. What are two ways to keep a printer's IP stable?</summary>

A static IP or an appropriate DHCP reservation.
</details>
<details><summary>5. Does successful printer ping guarantee a successful print job?</summary>

No; driver, service, permissions and a real print test are separate checks.
</details>

[← Previous lesson](10-dns-http-server.md) · [Course index](../README.md) · [Next lesson →](../04-switching-l2-security/12-vlan-fundamentals.md)
