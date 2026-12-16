Language: [বাংলায় পড়ুন](../../../course/08-enterprise-capstone/29-capstone-services-failover.md) | **English**

# 29. Enterprise Capstone: Services, Security and Failover

**Module:** 08 — Enterprise Capstone<br>
**Time:** Approximately 3–5 hours; build and troubleshooting may take longer<br>
**Prerequisite:** [Capstone Design and Baseline](28-enterprise-capstone-design.md)<br>
**Resources:** [Original capstone](../../capstone/README.md), [device configs](../../../labs/configs/capstone/HQ1.txt), [verification worksheet](../../../capstone/VERIFICATION.md). Use your own baseline `.pkt`.

## Learning objectives

- Configure DMZ DNS, HTTP, email and FTP and test each service separately.
- Explain the BR2 Wi-Fi ACL, voice DHCP and CME registration.
- Verify NAT/PAT separately from static TCP mapping.
- Fully power down HQ1 to test HSRP, branch defaults and new NAT flows.

## 1. Understand service paths

```text
BR1-PC -- BR1 -- private OSPF WAN -- HQ gateway -- DMZ DNS / WEB / MAIL / FTP
BR2 laptop -- WRT LAN/AP -- VLAN 30 -- BR2 inbound ACL -- private WAN -- DMZ
HQ phone -- voice VLAN 20 -- CME (option 150)       EXT-PC -- test ISP -- HQ PAT
```

Work only in an isolated simulator lab. First test the link, OSPF and HSRP baseline from lesson 28 and save a `.pkt` copy. Read the source configs first: role files include complete configurations including ACL and NAT. UI, features and commands can vary by Packet Tracer version. Every result below is **expected**, not a pass until you run it and collect evidence.

## 2. Four servers and application tests

Connect four separate Server-PT devices to HQ-SW Fa0/5–8 as planned. Each uses mask `255.255.255.0`, gateway `10.10.40.1` and DNS `10.10.40.10`.

| Server | IP | Services tab | Actual verification |
| --- | --- | --- | --- |
| DNS | `10.10.40.10` | DNS On; A records `www.campus.lab` → `10.10.40.20`, `mail.campus.lab` → `10.10.40.30`, `ftp.campus.lab` → `10.10.40.40` | Compare BR1-PC DNS settings and access by name versus IP. |
| WEB | `10.10.40.20` | HTTP On; identifiable lab-only page | BR1-PC browser `http://10.10.40.20`, then `http://www.campus.lab`. |
| MAIL | `10.10.40.30` | SMTP/POP3 On; domain `campus.lab`; `hq` and `br1` lab accounts | Send `br1@campus.lab` → `hq@campus.lab` from BR1 E-Mail client, then Receive and inspect Inbox on HQ client. |
| FTP | `10.10.40.40` | FTP On; lab user and required permissions | Make a test file on BR2 wired PC, `ftp 10.10.40.40`, log in, `dir`, `put` and `get`. |

BR1-PC uses `10.20.10.10/24`, gateway `10.20.10.1`, DNS `10.10.40.10`; HQ-PC uses `10.10.10.11/24`, gateway `10.10.10.1`, same DNS. Configure each email client with its own address/user and lab-only password; incoming POP3 and outgoing SMTP server `10.10.40.30`. A server ping alone does not prove HTTP works, nor does sending alone prove mail delivery. FTP and POP3 are plaintext in this lab, not a secure production design.

## 3. Wireless, ACLs and voice

**Wireless:** Connect BR2-SW Fa0/2 to WRT300N **Ethernet 1 LAN port**, not Internet port. Set WRT LAN `10.30.30.2/24`, DHCP off, SSID `BR2-Study`, WPA2-PSK and your own lab-only passphrase. Set laptop to the same SSID/PSK, `10.30.30.50/24`, gateway `10.30.30.1` and DNS `10.10.40.10`. This is a LAN-side access point, not an additional NAT router.

**ACLs:** BR2's `BR2_WIFI_IN` is inbound on the VLAN 30 subinterface. It denies Wi-Fi access to HQ admin, permits UDP/TCP 53 to DMZ DNS and TCP 80 to WEB, and denies other traffic to the DMZ. A later permit allows other destinations—do not interpret it as a universal deny-all. BR1/BR2 data subnets are also denied access to HQ admin. With endpoint settings and routing correct, expect:

| Source → destination | Expected | Evidence |
| --- | --- | --- |
| BR1 and BR2 wired PCs → HQ admin `10.10.99.10` | Deny | `show access-lists` on each branch; compare deny counters and other reachable destinations. |
| HQ data PC → HQ admin | Allow | Ping; branch inbound ACL is not on this source path. |
| BR2 Wi-Fi → `www.campus.lab` | Allow DNS and HTTP | Browser page; `show access-lists` permit counters. |
| BR2 Wi-Fi → DMZ web IP ping or FTP | Deny | ICMP/FTP tests and deny counters; HTTP working with failed ping is not contradictory. |

ACLs inspect traffic crossing the routed interface; they do not block direct Layer 2 traffic within one VLAN. Counters may increase for other traffic too, so compare them before and after targeted tests.

**Voice:** HQ-SW Fa0/4 → CME 2811 Fa0/0 access VLAN 20; HQ phones on Fa0/2–3, data access 10 and voice 20. Supply a power adapter if needed. Read [CME config](../../../labs/configs/capstone/CME.txt), check it matches, then apply it to CME. Voice pool gateway is `10.10.20.1` (HSRP), DHCP option 150 is `10.10.20.10` (CME)—different addresses. Check `show ip dhcp binding` and the actual extensions on phone screens; dial `1002` from whichever phone shows `1001`, then test ring/answer. A lease alone does not prove registration or call success. BR1 phone and remote registration are optional and need separate simulator verification.

## 4. NAT and the external test segment

HQ1 and HQ2 use separate ISP-facing addresses `198.51.100.1` and `198.51.100.5`. HQ1 config uses `ip nat inside source list 1 interface GigabitEthernet0/1 overload` for private `10.0.0.0/8` sources. HQ1's TCP/80 static mapping publishes WEB `10.10.40.20:80` → `198.51.100.1:80`; HQ2 has a separate `.5` mapping. Check NAT inside/outside markings and default routes in the respective role configs.

1. Ping test ISP loopback `192.0.2.100` from HQ or BR1 wired PC. On HQ1 use `show ip nat translations` and `show ip nat statistics` to match the new translation's source. This is not a real Internet test.
2. From EXT-PC `203.0.113.10/24`, gateway `203.0.113.1`, browse to `http://198.51.100.1` while HQ1 is active. Direct ping to private `10.10.40.20` is not expected to work; do not hide a fault by adding private routes to ISP.
3. Only WEB TCP/80 is published; do not claim DNS, mail or FTP are externally published. In normal operation inbound traffic via `.5` may fail due to asymmetric return/NAT; do not assume both addresses work simultaneously.

## 5. Controlled HQ1 failure and recovery

1. First record normal `show standby brief`, `show ip ospf neighbor`, `show ip route 0.0.0.0` on BR1/BR2, NAT translations on HQ1 and the application tests above in the worksheet.
2. Only in the isolated lab, **power HQ1 completely off**, not merely one HQ interface. Wait for convergence. Run `show standby brief` on HQ2, `show ip route 0.0.0.0` on branches and `show ip nat translations` on HQ2 for new flows.
3. Expect HQ2 Active for HQ VLANs; BR1/BR2 floating defaults use `10.255.12.1`/`10.255.22.1` respectively; new outbound flows translate to HQ2's `.5` address. From EXT-PC test a **new** browser request to `http://198.51.100.5`; `.1` is then down. The same public IP does not automatically move to HQ2.
4. Power HQ1 back on; after convergence and preemption, retest HSRP, routes and services with new sessions. Existing NAT sessions may break. This design does not itself recover ISP, HQ-SW or DMZ server failures; an upstream-only failure is not guaranteed to trigger the floating default.

## 6. Evidence and troubleshooting

For each test record source, destination/protocol, expected, actual, timestamp and relevant `show` output in the [worksheet](../../../capstone/VERIFICATION.md). If it fails, inspect cable/interface → VLAN/trunk → IP/gateway → OSPF/route → ACL/NAT → application. For example, if a phone gets IP but no DN, check option 150, CME and the phone screen; if Wi-Fi name access fails, check SSID, client DNS and ACL counters. Packet Tracer has not been run here; source expectations are not observed successes.

## 7. Quiz

<details><summary>1. Are option 150 and the voice gateway the same IP?</summary>

No; here option 150 is CME `10.10.20.10`, while the gateway is HSRP `10.10.20.1`.
</details>
<details><summary>2. Why might Wi-Fi web access work while web-IP ping fails?</summary>

The ACL permits HTTP and DNS but does not permit ICMP to the DMZ.
</details>
<details><summary>3. How do PAT and static TCP mapping differ?</summary>

PAT can translate multiple inside sources to an outside address/port; a static mapping forwards a specific outside TCP port to a specific inside service.
</details>
<details><summary>4. Does HQ2 take over the same WEB public IP when HQ1 fails?</summary>

No; this lab uses HQ2's separate `.5` test address.
</details>
<details><summary>5. Does a DHCP lease prove a phone call works?</summary>

No; test registration and ring/answer separately.
</details>

[← Previous lesson](28-enterprise-capstone-design.md) · [Course index](../README.md) · [Next lesson →](30-final-assessment.md)
