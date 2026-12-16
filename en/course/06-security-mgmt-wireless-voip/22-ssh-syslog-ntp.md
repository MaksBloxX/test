Language: [বাংলায় পড়ুন](../../../course/06-security-mgmt-wireless-voip/22-ssh-syslog-ntp.md) | **English**

# 22. SSH, Syslog and NTP

**Module:** 06 — Security, Management, Wireless and VoIP  
**Time:** About 90 minutes  
**Prerequisites:** [Router CLI](../03-cli-core-services/08-router-cli-basics.md), [IPv4 Addressing](../02-ipv4-subnetting/05-ipv4-addressing.md)  
**Lab file:** No new `.pkt` is supplied; build the topology in Packet Tracer. Additional SSH troubleshooting practice: [fault script](../../../labs/faults/broken-06-ssh-lockout.ios).

## Learning objectives

- Explain the distinct roles of SSH, NTP and Syslog.
- Configure router remote access with a local user and SSHv2.
- Verify NTP synchronization and centralized Syslog.
- Understand Syslog severity and lab-credential limitations.

## 1. Three management services

**SSH** provides an encrypted remote CLI session; ordinary Telnet is not encrypted. **NTP** helps synchronize a device's clock to a configured time source. **Syslog** can send event messages locally or to a central server; accurate time makes it easier to correlate events across devices. SSH commonly uses TCP 22, NTP UDP 123, and conventional Syslog UDP 514.

```text
Admin PC -- SSH/TCP 22 --> R1 -- NTP/UDP 123 --> Server0
                            `--- Syslog/UDP 514 --> Server0
```

Do not assume ordinary UDP Syslog or the unauthenticated NTP shown here are inherently encrypted or authenticated. Real networks require planning for management networks, access policy, appropriate authentication and secure logging.

## 2. Lab topology and IP plan

Use one 1941 router, a 2960 switch, an admin PC and a server. Connect router G0/0, the PC and server to separate switch ports with copper straight-through cables. Match interface names to your model.

| Device | IPv4 / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| Admin PC | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| Server0 | `192.168.10.100 / 255.255.255.0` | `192.168.10.1` |

Set addresses from the table under **Desktop → IP Configuration** on the PC and server. This topology uses one subnet; the gateway illustrates access to other networks, but no internet route is configured here.

## 3. Router interface and SSH configuration

Enter `no` if the router CLI shows the initial dialog. The password below is **only for an isolated lab**; use separate strong secrets and approved credential management in real environments. From user EXEC run:

```text
enable
configure terminal
hostname R1
ip domain-name lab.example.test
no ip domain-lookup
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
no shutdown
exit
username labadmin privilege 15 secret LabOnly-ChangeMe123
```

Now issue this command in the same global configuration mode:

```text
crypto key generate rsa
```

When prompted for the RSA modulus, enter `2048` if supported. Packet Tracer/models may have a lower maximum or a different prompt; check device support and security policy. After key generation:

```text
ip ssh version 2
line vty 0 4
login local
transport input ssh
exec-timeout 5 0
logging synchronous
end
```

`login local` uses the local user database; `transport input ssh` permits SSH on **these selected VTY lines**. Review any other VTY lines separately. `logging synchronous` makes console output easier to read; it is not a security control. This concise example is not a complete production hardening checklist.

## 4. Verify SSH

On the router in privileged EXEC:

```text
show ip interface brief
show ip ssh
show running-config
```

Check G0/0 is up/up and SSHv2 enabled. Password hashes or secrets in the running configuration can be sensitive; do not share them publicly. On PC → **Desktop → Command Prompt**:

```text
ping 192.168.10.1
ssh -l labadmin 192.168.10.1
```

Enter the lab-only password above when prompted. Expect the router prompt if login succeeds; use `exit` when finished. SSH client and key support can vary by simulator version. In an authorized lab you can also attempt Telnet to verify rejection on the selected VTY lines; do not scan production services.

## 5. NTP and Syslog configuration

Turn on Server0 → **Services → NTP** and **Services → SYSLOG**; check that your simulator supports these services/GUI. From router privileged EXEC:

```text
configure terminal
ntp server 192.168.10.100
service timestamps log datetime msec
logging host 192.168.10.100
logging trap informational
end
copy running-config startup-config
```

`ntp server` specifies the time source; `service timestamps` formats log timestamps. `logging host` specifies the destination and `logging trap informational` sets the threshold for informational and more severe messages. Accept the default filename at the save prompt.

### Verification

After allowing time, and subject to simulator support, run on the router:

```text
show clock
show ntp status
show logging
```

Use `show ntp status` to check whether synchronization actually occurred; an `ntp server` command alone is not proof. To test Syslog, create a loopback and change its state **in the isolated lab**:

```text
configure terminal
interface loopback 99
shutdown
no shutdown
end
```

Check Server0 → **Services → SYSLOG** for received events and inspect router `show logging`. Timing, event generation and GUI support vary by device/version.

## 6. Syslog severity

| Level | Name | Illustrative meaning |
| --- | --- | --- |
| 0 | Emergency | System unusable |
| 1 | Alert | Immediate action needed |
| 2 | Critical | Critical condition |
| 3 | Error | Error condition |
| 4 | Warning | Warning condition |
| 5 | Notification | Normal but significant event |
| 6 | Informational | Informational event |
| 7 | Debugging | Detailed debugging message |

Lower numbers are more severe. The `informational` threshold generally includes levels 0–6, not level 7.

## 7. Troubleshooting

- **SSH fails:** Check PC/router IP and ping, RSA keys, `show ip ssh`, local user and `login local`/`transport input ssh` on the correct VTY lines.
- **NTP unsynchronized:** Check server service, IP reachability, time and `show ntp status`; simulator time advancement or support may be limited.
- **No Syslog:** Check server service/IP, `logging host`, severity threshold and the router event.
- **Interface down:** Check cables, switch ports and router `no shutdown`. Obtain authorization and ensure recovery access before changing configuration or credentials on real equipment.

## Additional lab: identify SSH lockout and recover via console

First test the SSH baseline above and save a **separate `.pkt` copy**. Use this fault only in an isolated simulator; never on a remote-only device without confirmed local console recovery. Initially record R1 `show ip ssh`, `show running-config`, `show ip interface brief` and the actual result of `ssh -l labadmin 192.168.10.1` from the PC; do not expose secrets in logs.

Apply the fault on R1's **console CLI** (this intentionally disables access):

```text
enable
configure terminal
line vty 0 4
 no login local
 transport input none
end
show running-config
```

Try a new SSH connection from the PC and separately check network reachability with `ping 192.168.10.1`. Ping can work while SSH is rejected. Inspect VTY configuration and `show ip ssh` on the R1 console; an RSA key alone does not prove authentication or VTY transport is correct. This test also corresponds to [broken-lab case 06](../07-troubleshooting-practice/27-broken-labs-challenge.md).

**Recovery**, on the same R1 console, provided the baseline local user/key exist and are authorized:

```text
configure terminal
line vty 0 4
 login local
 transport input ssh
end
show ip ssh
show running-config
```

Open a **new** SSH session from the PC, test login and `exit`, and record ping, SSH and console results separately. Other VTY lines or AAA policies also require review if present. Only after restoring the lab baseline, run `copy running-config startup-config` if appropriate; do not save the fault configuration. Packet Tracer command and SSH support vary by model/version; this run has not been performed here.

## 8. Quiz

<details><summary>1. What is SSH's main advantage over ordinary Telnet?</summary>

SSH encrypts the remote session.
</details>
<details><summary>2. Which VTY command uses the router's local usernames?</summary>

`login local`.
</details>
<details><summary>3. Where can NTP synchronization be verified?</summary>

With `show ntp status`, and `show clock` for the time.
</details>
<details><summary>4. Which is more severe, Syslog level 3 or 6?</summary>

Level 3 (Error) is more severe.
</details>
<details><summary>5. Does configuring `logging host` prove the server received a log?</summary>

No; check the server service and actual message receipt.
</details>

[← Previous lesson](21-acl-nat.md) · [Course index](../README.md) · [Next lesson →](23-wireless-lan-wlc.md)
