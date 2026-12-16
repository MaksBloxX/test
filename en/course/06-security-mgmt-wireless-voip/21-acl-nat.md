Language: [বাংলায় পড়ুন](../../../course/06-security-mgmt-wireless-voip/21-acl-nat.md) | **English**

# 21. ACLs and NAT: Filtering and Translation

**Module:** 06 — Security, Management, Wireless and VoIP  
**Time:** About 120 minutes  
**Prerequisites:** [IPv4 Addressing](../02-ipv4-subnetting/05-ipv4-addressing.md), [Static Routing](../05-routing-redundancy-ipv6/17-static-default-routing.md)  
**Lab file:** No new `.pkt` is supplied for this combined lab; build it in Packet Tracer.

## Learning objectives

- Explain standard and extended ACLs and implicit deny.
- Understand wildcard masks, ACL direction and rule order for filtering.
- Distinguish static NAT, dynamic NAT and PAT.
- Configure an extended ACL and PAT on a router and verify results.
- Inspect ACL matches and NAT translations separately.

## 1. ACLs: which traffic is permitted?

An **Access Control List (ACL)** is an ordered list of permit/deny rules. IOS generally applies the first matching rule; an implicit `deny` is at the end. A **standard IPv4 ACL** primarily matches source IPv4 addresses. An **extended IPv4 ACL** can match specific traffic by source and destination, protocol and TCP/UDP port. The interface and direction (`in` or `out`) on which an ACL is applied affect the result.

In a wildcard mask, a `0` bit must match and a `1` bit is ignored. For example, `192.168.10.0 0.0.0.255` covers a `/24` address range. `host 192.168.10.10` means one address and `any` means any address. ACLs are one part of security, not a complete firewall policy on their own.

For example, the standard ACL `access-list 5 permit 192.168.10.0 0.0.0.255` matches a source range. Applying it with `ip access-group 5 in` denies unmatched traffic implicitly—do not apply it on a real network without understanding the correct interface, direction and required permits.

## 2. NAT and PAT: which address changes?

**NAT** translates addresses; **static NAT** uses a fixed mapping, **dynamic NAT** uses a pool, and **PAT/NAT overload** can distinguish many flows sharing one translated address by ports. Translation does not replace routing or security policy. An ACL used in NAT configuration is not necessarily a traffic filter: it can identify which inside sources should be translated.

```text
PC-A .10 --\
            SW1 -- R1 G0/0 (inside) -- R1 G0/1 (outside) -- Server .10
PC-B .11 --/      192.168.10.1        198.51.100.1        198.51.100.10
                  ACL in + PAT        documentation/test subnet
```

## 3. Lab: ACL + PAT

Use one router, one switch, two PCs and one server. Connect both PCs to the switch and the switch to R1 G0/0. Connect R1 G0/1 to the server's Ethernet interface; choose cables and interfaces appropriate to the model. `198.51.100.0/24` is a documentation/test subnet—not the real internet.

| Device | IP / mask | Gateway |
| --- | --- | --- |
| PC-A | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| PC-B | `192.168.10.11 / 255.255.255.0` | `192.168.10.1` |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | inside |
| R1 G0/1 | `198.51.100.1 / 255.255.255.0` | outside |
| Server | `198.51.100.10 / 255.255.255.0` | `198.51.100.1` |

Set static IP, mask and gateway on the PCs and server under **Desktop → IP Configuration**. Turn Server → **Services → HTTP** On and put test text in `index.html`. This lab uses HTTP; do not use real sensitive data or credentials.

**Expected policy:** deny TCP port 80 from PC-A to the server; permit HTTP from PC-B; permit other IP traffic from both in this example. The ACL rule blocks only PC-A's HTTP test—not all server access.

### R1 configuration

Enter `no` if the router CLI shows the initial dialog. Run from user EXEC, matching interface names to the model:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
ip nat inside
no shutdown
exit
interface gigabitEthernet 0/1
ip address 198.51.100.1 255.255.255.0
ip nat outside
no shutdown
exit
ip access-list extended BLOCK_A_HTTP
deny tcp host 192.168.10.10 host 198.51.100.10 eq 80
permit ip any any
exit
interface gigabitEthernet 0/0
ip access-group BLOCK_A_HTTP in
exit
access-list 1 permit 192.168.10.0 0.0.0.255
ip nat inside source list 1 interface gigabitEthernet 0/1 overload
end
copy running-config startup-config
```

`BLOCK_A_HTTP` is an inbound filter on the inside interface; `access-list 1` only selects inside sources for NAT. `permit ip any any` permits other IP traffic in this lab, not an automatic production recommendation. Accept the default filename at the save prompt.

## 4. Verification

1. On the router, use `show ip interface brief` and `show ip route` to check interfaces `up/up` and both connected networks. Check that the server gateway is `198.51.100.1`.
2. From PC-A and PC-B test `ping 198.51.100.10`. ICMP is not denied; the initial packet can time out during ARP.
3. Open `http://198.51.100.10` in both PC browsers. Expected: PC-A's HTTP fails, PC-B receives the server page. Verify the actual result yourself in Packet Tracer.
4. On the router in privileged EXEC:

```text
show access-lists
show ip interface gigabitEthernet 0/0
show ip nat translations
show ip nat statistics
```

Look for extended ACL deny/permit match counters, the inbound ACL on G0/0, and a NAT translation after PC-B generates traffic. Dynamic translations can expire; send traffic and check again. `show access-lists` may also show NAT ACL 1: its use differs from an interface traffic filter. Output and feature support vary by model/version.

## 5. Troubleshooting

- **Neither PC gets HTTP:** Check server HTTP On, server IP/gateway, cables, router interfaces and PAT configuration.
- **PC-A gets HTTP:** Check ACL rule order, destination/port, interface and inbound direction, and match counters. Make a fresh request if browser cache or an old connection exists.
- **PC-B gets ping but no page:** Check HTTP service, ACL permit and TCP translation; ping success does not prove HTTP success.
- **Translation table empty:** Check inside/outside designation, NAT ACL, overload interface and new traffic.
- Before changing ACLs/NAT on real devices, obtain authorization and verify existing policy and a rollback plan.

## 6. Quiz

<details><summary>1. In what order are ACL rules matched?</summary>

In order; the first matching rule generally determines the decision.
</details>
<details><summary>2. What happens if no ACL rule matches?</summary>

The implicit deny applies.
</details>
<details><summary>3. Why use an extended ACL here?</summary>

To distinguish a particular source, destination and TCP port 80.
</details>
<details><summary>4. How can PAT use one address for many flows?</summary>

It can distinguish flows using ports in translations.
</details>
<details><summary>5. Is NAT ACL 1 an interface traffic filter in this lab?</summary>

No; it selects inside sources for NAT. A separate extended ACL filters on the interface.
</details>

[← Previous lesson](../05-routing-redundancy-ipv6/20-ipv6-slaac-routing.md) · [Course index](../README.md) · [Next lesson →](22-ssh-syslog-ntp.md)
