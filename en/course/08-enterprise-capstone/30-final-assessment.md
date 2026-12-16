Language: [বাংলায় পড়ুন](../../../course/08-enterprise-capstone/30-final-assessment.md) | **English**

# 30. Final Assessment and Network Handover

**Module:** 08 — Enterprise Capstone<br>
**Time:** 3–4 hours or multiple sessions<br>
**Prerequisites:** [Capstone Design](28-enterprise-capstone-design.md) and [Services and Failover](29-capstone-services-failover.md)<br>
**Lab:** Your own capstone `.pkt`; see the [original capstone](../../capstone/README.md) for expected outcomes and the [verification worksheet](../../../capstone/VERIFICATION.md) for actual evidence.

## Learning objectives

- Create an authorized topology and test plan from requirements.
- Test connectivity, services, security and a specific failover behavior.
- Troubleshoot a fault and document correction and recovery.
- Produce a reproducible handover for another learner or administrator.

## 1. Assessment: what will you build?

Build or reconstruct the HQ, BR1, BR2 and test ISP topology from the preceding two lessons in your own Packet Tracer. Include HQ data, voice, DMZ and admin VLANs; HSRP on two HQ routers; OSPF over four private WAN links; branch floating defaults; DNS/HTTP/MAIL/FTP, BR2 Wi-Fi, ACLs, PAT and HQ voice. This is an isolated lab; the ISP is not the real Internet.

```text
Requirements -> IP/port plan -> build -> baseline tests -> controlled fault
       -> recovery tests -> evidence -> handover
```

First draw and label both ports, subnet and gateway for each link. Read each role's configuration and model support; do not paste one file onto another device by assumption. Save the state and a separate `.pkt` copy before changes. This is not a new ready-made `.pkt`.

## 2. Requirements and evidence matrix

| # | Requirement | Test and expected result | Evidence to record |
| --- | --- | --- | --- |
| 1 | Four private WANs | Each serial interface up/up, neighbor IP reachable | `show ip interface brief` at both ends, ping, DCE clock |
| 2 | OSPF area 0 | Two FULL serial neighbors on each of four enterprise routers; remote LAN routes | `show ip ospf neighbor`, `show ip route`; ISP is not a private peer |
| 3 | HQ gateway redundancy | HQ1 Active, HQ2 Standby in four HQ VLANs; `.1` VIP | `show standby brief` on both routers, HQ host gateway ping |
| 4 | DMZ services | Wired client HTTP by DNS name, email receive, FTP file transfer | Client source, URL, inbox and `put/get` results |
| 5 | BR2 Wi-Fi and ACL | Wi-Fi DNS/HTTP allowed; DMZ ping/FTP and HQ admin denied | Browser, negative tests and BR2 `show access-lists` counters |
| 6 | External test and voice | PAT to test ISP loopback; EXT-PC → HQ1 public HTTP; HQ phones register and call | `show ip nat translations`, browser, phone screens and ring/answer |
| 7 | Specific HQ1 failure | After HQ1 fully powers off, HQ2 active, branch backup defaults and new NAT flows | HSRP, route, NAT output and HQ2 public HTTP; convergence time |
| 8 | Recovery | After HQ1 returns, retest routes, gateways and services with new sessions | Recovery time, actual results and limitations |

These are **expectations**, not successes. A failed ping may be the expected result in a negative test; consider interface state, ACL counters and other allowed traffic before concluding. Do not infer application success from a default route or HSRP alone.

## 3. Run tests in order

1. Write your own `plan.json`-style address/port table and filename; verify actual cables for all four WANs, both trunks and endpoints. You may compare against the [supplied plan](../../../labs/configs/capstone/plan.json) without changing it.
2. Check LAN and WAN interfaces: router `show ip interface brief`, switch `show vlan brief` and `show interfaces trunk`; ping each directly connected neighbor.
3. Use `show ip ospf neighbor`, `show ip route` and `show standby brief` on HQ and branch devices as applicable. Start application tests only after routed paths work.
4. From BR1 wired PC browse to `http://10.10.40.20` and `http://www.campus.lab`; send mail from BR1 to HQ and Receive on the HQ client; `put/get` an FTP file from the BR2 wired client. Record each actual output or GUI result.
5. Test browser, DMZ ping and FTP from BR2 Wi-Fi. Test `10.10.99.10` access from BR1 and BR2 wired clients and use HQ data PC as a control. Compare branch `show access-lists` counters before and after.
6. Ping `192.0.2.100` from an HQ or BR1 PC and inspect `show ip nat translations` on HQ1. Test `http://198.51.100.1` from EXT-PC. Read the displayed extensions and test a call between the two HQ phones.
7. In the lab **power HQ1 completely off**; wait for convergence, then test HQ2 HSRP, branch `show ip route 0.0.0.0`, new outbound translations and `http://198.51.100.5` from EXT-PC. Restore HQ1 and retest with new connections. This is not same-public-IP failover, and an upstream-only fault does not always change the floating route.

Voice, wireless and some commands may not be supported by your simulator version. Record unsupported or unobserved outcomes as **not tested/unsupported**; do not mark assumptions as passes.

## 4. Troubleshooting challenge

Only in an isolated lab, start from a baseline copy and introduce **one** fault, such as a wrong BR2 client gateway, a required VLAN removed from a trunk allowed list, or wrong DNS on BR2 Wi-Fi. Write the rollback before changing anything. Run a test and collect evidence; inspect configuration and test output to identify the root cause; correct it and rerun the same negative and positive tests. Then return to baseline. Do not introduce deliberate faults in production.

| Record | Your answer |
| --- | --- |
| Fault and affected source/destination | Write here |
| Expected versus observed behavior | Write here |
| Command/GUI evidence identifying the cause | Write here |
| Correction and rollback | Write here |
| Result after repeating the same tests | Write here |

If multiple causes are possible, first choose a test that distinguishes them. For example, if a Wi-Fi browser fails, check SSID and client IP/DNS, gateway, DNS/HTTP ACL counters and server service; because DMZ ping is blocked, do not conclude the server is down from that ping alone.

## 5. Handover and self-assessment

Complete the following and let another person repeat the lab:

- `.pkt` filename, Packet Tracer version, date and lab-only scope.
- Topology, address/VLAN/port table, device roles and config versions used.
- Source, destination, protocol, time, expected, actual and `show`/GUI evidence for each test; pass, fail, not tested or unsupported.
- Changes and rollback, known limitations, incomplete tests and reproduction steps.
- Do not write test-account passwords in the handover; use a separate secure method if needed.

**Your scorecard:** Mark each of the eight requirements above pass/fail/not tested with evidence. Claim all eight pass only with actual evidence for all conditions; state clearly if any test remains. Packet Tracer has not been run here and no successful `.pkt` outcome is claimed. The [original capstone](../../capstone/README.md) remains available for the full scenario and troubleshooting.

## A repeatable handover record

Fill this template from your own observations; do not submit placeholders as actual results. Omit personal credentials, passwords and secrets.

```text
Lab file and simulator version: [fill in]
Topology/plan version and date: [fill in]
Test ID, source, destination, protocol: [fill in]
Baseline / expected: [fill in]
Actual output or GUI evidence and time: [fill in]
Status: PASS / FAIL / NOT TESTED / UNSUPPORTED
Changed device/interface, change and rollback: [fill in]
How the next tester can repeat the same test: [fill in]
```

For example, in an HQ1 power-off test, separately record HQ2 `show standby brief`, BR1/BR2 `show ip route 0.0.0.0`, new HQ2 `show ip nat translations`, a fresh `.5` HTTP test from EXT-PC and the time of each. If one output is missing, that portion is **NOT TESTED**, not an overall pass. Record recovery tests on new sessions after restoring HQ1 separately; do not assume established NAT sessions survive. This template does not claim any actual lab result.

## 6. Quiz

<details><summary>1. Does a route in `show ip route` prove HTTP works?</summary>

No; DNS, ACL, server service and browser tests need separate verification.
</details>
<details><summary>2. What is evidence for a negative ACL test?</summary>

The expected deny from the specified source, relevant counters and a control test of another allowed path.
</details>
<details><summary>3. Why is shutting only HQ1's LAN interface insufficient for this failover test?</summary>

The branch's preferred static next hop may remain reachable; this scenario tests complete HQ1 power loss.
</details>
<details><summary>4. What should you record if a simulator command is unsupported?</summary>

Unsupported/not tested with version and limitation; not a pass.
</details>
<details><summary>5. Why separate expected and actual in handover?</summary>

To distinguish design assumptions from proven outcomes and help another person retest.
</details>

[← Previous lesson](29-capstone-services-failover.md) · [Course index](../README.md)
