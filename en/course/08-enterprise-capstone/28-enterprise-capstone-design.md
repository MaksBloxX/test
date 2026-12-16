Language: [বাংলায় পড়ুন](../../../course/08-enterprise-capstone/28-enterprise-capstone-design.md) | **English**

# 28. Enterprise Capstone: Design and Baseline

**Module:** 08 — Enterprise Capstone<br>
**Time:** Approximately 3–5 hours for planning and baseline build<br>
**Prerequisites:** [VLANs and trunks](../04-switching-l2-security/13-trunk-inter-vlan-roas.md), [OSPF](../05-routing-redundancy-ipv6/18-dynamic-routing-ospf.md), [HSRP](../05-routing-redundancy-ipv6/19-hsrp-gateway-redundancy.md)<br>
**Resources:** [Full original capstone](../../capstone/README.md), [IP and port plan](../../../labs/configs/capstone/plan.json), [device configurations](../../../labs/configs/capstone/HQ1.txt), [blank verification log](../../../capstone/VERIFICATION.md).

## Learning objectives

- Read the logical and physical design of HQ, two branches and a test ISP.
- Plan VLANs, gateways, WAN addresses and each device's role.
- Build a switching and routing baseline in an isolated lab before service tests.
- Record expected results separately from actual evidence for later integration tests.

## 1. Design goals and limits

This capstone combines two HQ gateways and a shared server VLAN, separate BR1/BR2 LANs and four independent private WAN links. Practice HQ client gateway HSRP, site-to-site OSPF, PAT for external tests, plus access control, voice and wireless. The ISP is a **test router**, not the real Internet. A DMZ VLAN is not itself a firewall.

```text
                         [test ISP] --- EXT-PC
                           /    \
                        HQ1      HQ2
                         | \    / |        HQ-SW -- data / voice / DMZ / admin
                         |  \  /  |                  (HQ1 and HQ2 trunks)
                         |   \/   |
                         |   /\   |       four separate /30 serial links
                         |  /  \  |
                         BR1    BR2
                          |      |
                       BR1-SW  BR2-SW -- Wi-Fi AP (LAN port)
```

This is logical: HQ1 and HQ2 each have **one separate link to each branch** and one trunk to HQ-SW. A physical port cannot hold multiple cables. This design is neither a ready-made `.pkt` nor a successful traffic test. Build and test it yourself in Packet Tracer; commands and features can vary by version and model.

## 2. Device and port plan

| Role | Suggested device | Purpose |
| --- | --- | --- |
| HQ1, HQ2, BR1, BR2 | Four 2911s, each with HWIC-2T | Four private serial WANs, HQ gateways and branch routing |
| ISP | One 2911 | Separate external test network and loopback |
| HQ-SW, BR1-SW, BR2-SW | Three 2960s | VLAN access and router trunks |
| CME | One 2811 | HQ voice DHCP and call control |
| Endpoints | PCs, four servers, two HQ IP phones, BR2 laptop and WRT300N | Data, DMZ, voice and Wi-Fi tests |

Power off each router before installing HWIC, insert the module and power it on. With each serial cable's DCE end at HQ, the supplied HQ config's `clock rate 64000` is on the correct side; confirm with `show controllers serial 0/0/0` and `show controllers serial 0/0/1`. If ports or DCE sides differ, update the plan and configuration at **both endpoints**.

| WAN | HQ endpoint | Branch endpoint | Network |
| --- | --- | --- | --- |
| HQ1–BR1 | HQ1 S0/0/0 `10.255.11.1` | BR1 S0/0/0 `10.255.11.2` | `10.255.11.0/30` |
| HQ2–BR1 | HQ2 S0/0/0 `10.255.12.1` | BR1 S0/0/1 `10.255.12.2` | `10.255.12.0/30` |
| HQ1–BR2 | HQ1 S0/0/1 `10.255.21.1` | BR2 S0/0/0 `10.255.21.2` | `10.255.21.0/30` |
| HQ2–BR2 | HQ2 S0/0/1 `10.255.22.1` | BR2 S0/0/1 `10.255.22.2` | `10.255.22.0/30` |

HQ1/HQ2 G0/0 trunk to HQ-SW Gi0/1 and Gi0/2 respectively. BR1/BR2 G0/0 trunk to their own switch Gi0/1. See the [original capstone](../../capstone/README.md) and `plan.json` for the complete switch access-port, ISP and endpoint mapping.

## 3. VLAN and gateway plan

| Site / purpose | VLAN | Network | Gateway |
| --- | --- | --- | --- |
| HQ data | 10 | `10.10.10.0/24` | HSRP `10.10.10.1` |
| HQ voice | 20 | `10.10.20.0/24` | HSRP `10.10.20.1` |
| HQ DMZ | 40 | `10.10.40.0/24` | HSRP `10.10.40.1` |
| HQ admin | 99 | `10.10.99.0/24` | HSRP `10.10.99.1` |
| BR1 data / voice | 10 / 20 | `10.20.10.0/24` / `10.20.20.0/24` | `10.20.10.1` / `10.20.20.1` |
| BR2 data / Wi-Fi | 10 / 30 | `10.30.10.0/24` / `10.30.30.0/24` | `10.30.10.1` / `10.30.30.1` |

In HQ VLANs HQ1's actual interface is `.2`, HQ2's `.3`, and the virtual gateway `.1`. HQ1's HSRP priority is 120 versus HQ2's 100; both preempt. HSRP protects HQ host gateways, not branch gateways. BR1 and BR2 use their own routers. HQ DNS is `10.10.40.10`, WEB `10.10.40.20`, MAIL `10.10.40.30`, FTP `10.10.40.40`; each gateway is `10.10.40.1`.

ISP test loopback is `192.0.2.100/32`; HQ1–ISP uses `198.51.100.0/30`, HQ2–ISP `198.51.100.4/30`, and the EXT-PC network `203.0.113.0/24`. These are documentation prefixes, not real public Internet connectivity.

## 4. Build: start with the baseline

1. Place devices in Packet Tracer, install serial modules and cables, and label each port according to the plan. Save a separate initial project.
2. Read the role-specific [HQ-SW](../../../labs/configs/capstone/HQ-SW.txt), [BR1-SW](../../../labs/configs/capstone/BR1-SW.txt), and [BR2-SW](../../../labs/configs/capstone/BR2-SW.txt) configs. When model/interface and VLAN plan match, apply them in sections to **only the matching device**. Verify with `show vlan brief` and `show interfaces trunk`.
3. Use [ISP](../../../labs/configs/capstone/ISP.txt), [HQ1](../../../labs/configs/capstone/HQ1.txt), [HQ2](../../../labs/configs/capstone/HQ2.txt), [BR1](../../../labs/configs/capstone/BR1.txt), and [BR2](../../../labs/configs/capstone/BR2.txt) files for their respective roles. These complete templates configure more than the baseline, including OSPF, HSRP, ACLs and NAT; understand each section and check it against your lab first. Stop on `% Invalid input`, check model/command and record limitations in later tests.
4. On routers, inspect `show ip interface brief`, ping each direct WAN neighbor, and check `show ip ospf neighbor` and `show ip route`. Private WANs use OSPF area 0; ISP is not a private OSPF neighbor. Two FULL serial peers per enterprise router are **expected**, not observed.
5. Check `show standby brief` on HQ1/HQ2; expect HQ1 Active and HQ2 Standby for four HQ VLANs. Set HQ-PC to `10.10.10.11/24`, gateway `10.10.10.1`, and ping the gateway. If client reachability fails, inspect interfaces, VLANs, trunks and HSRP in order.
6. Complete `copy running-config startup-config`, accepting the default filename at the save prompt; then use **File → Save As** for your own `.pkt`. Save another copy before changes.

For example, only on BR1, after both WANs and neighbors work, the floating-default portion of the complete role config is:

```text
ip route 0.0.0.0 0.0.0.0 10.255.11.1
ip route 0.0.0.0 0.0.0.0 10.255.12.1 20
```

The first is preferred; the second has administrative distance 20. Check next-hop reachability and route selection. An upstream link or ISP failure alone will not necessarily remove this static route; test a specific fault such as **powering HQ1 completely off**. Do not assume Internet failover or automatic recovery for every failure.

## 5. Verification and next steps

| Test | Expected | Your actual evidence |
| --- | --- | --- |
| `show interfaces trunk` | Planned trunks and allowed VLANs | Record output/time yourself |
| Ping each WAN neighbor | Reachability at both ends of all four links | Your ping result |
| `show ip ospf neighbor` | Two FULL serial peers per enterprise router | Record neighbor IDs/states |
| `show standby brief` | HQ1 Active, HQ2 Standby for four HQ VLANs | Record actual states |
| HQ-PC → `10.10.10.1` | Ping HQ virtual gateway | Record actual result |

The full service, ACL, NAT, voice, wireless and failover build and tests are in the [original capstone steps](../../capstone/README.md). Record real results separately in the [verification worksheet](../../../capstone/VERIFICATION.md). Packet Tracer labs have not been run here; the full source and configs remain preserved until migration is verified.

## 6. Quiz

<details><summary>1. Why is the HQ client virtual gateway `.1`?</summary>

It is the HSRP virtual address; the two physical routers use `.2` and `.3` respectively.
</details>
<details><summary>2. Is ISP a private OSPF peer?</summary>

No; OSPF is confined to the enterprise private WANs.
</details>
<details><summary>3. What must be checked at the DCE end?</summary>

The serial controller's DCE side and the clock rate required there.
</details>
<details><summary>4. Why use AD 20 on the floating static route?</summary>

A backup with higher administrative distance may be selected when the preferred static route is absent.
</details>
<details><summary>5. Is a DMZ VLAN itself a firewall?</summary>

No; a separate VLAN and firewall policy are different things.
</details>

[← Previous lesson](../07-troubleshooting-practice/27-broken-labs-challenge.md) · [Course index](../README.md) · [Next lesson →](29-capstone-services-failover.md)
