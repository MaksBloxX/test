Language: [বাংলায় পড়ুন](../../../course/06-security-mgmt-wireless-voip/23-wireless-lan-wlc.md) | **English**

# 23. Wireless LAN: Home Wi-Fi and WLC

**Module:** 06 — Security, Management, Wireless and VoIP  
**Time:** About 120 minutes  
**Prerequisites:** [DHCP and DORA](../03-cli-core-services/09-dhcp-dora.md), [VLAN Fundamentals](../04-switching-l2-security/12-vlan-fundamentals.md)  
**Lab file:** No new `.pkt` is supplied; build both labs below yourself.

## Learning objectives

- Explain the roles of SSIDs, APs, wireless clients and WLCs.
- Configure security and DHCP for home Wi-Fi.
- Understand lightweight APs, WLCs and CAPWAP.
- Verify wireless association, IP and gateway separately.
- Distinguish radio, authentication, DHCP and controller problems.

## 1. Wireless architecture

An **SSID** names a wireless network; a client associates by radio with an access point (**AP**). In smaller networks, an autonomous AP or home wireless router can manage Wi-Fi settings locally. In an enterprise design, a **Wireless LAN Controller (WLC)** can centrally manage WLANs and policy for multiple lightweight APs. Lightweight APs and controllers commonly communicate using CAPWAP; actual discovery, management, VLAN and traffic paths vary with the forwarding mode and deployment.

Compared with 2.4 GHz, 5 GHz generally offers more channels with a range trade-off; actual range depends on walls, environment and devices. For 2.4 GHz 20 MHz channel planning, 1, 6 and 11 are a common non-overlapping set; follow country-specific channel rules.

```text
Home:       Client ))) [Wireless router: AP + DHCP + gateway]
Enterprise: Client ))) [Lightweight AP] -- switch -- [WLC]
                                       `-- DHCP / wired network
```

WPA2-Personal generally uses a pre-shared key; enterprise authentication is a separate design. Use modern device-supported security, strong unique passphrases and approved policy in real deployments. The keys below are only for isolated labs.

## 2. Lab A: home Wi-Fi

Use one WRT300N wireless router, a Laptop-PT and an optional smartphone. There is no WAN/ISP in this lab; test only local association and gateway ping.

1. Check whether the laptop has a wireless interface. If needed, power it off in the **Physical** tab, insert a compatible WPC300N module and power it back on. The module may already be present depending on model/version.
2. Under WRT300N → **GUI → Setup → Basic Setup**, set LAN IP `192.168.0.1`, mask `255.255.255.0`, DHCP enabled and start IP `192.168.0.100`; **Save Settings**.
3. Under **Wireless → Basic Wireless Settings**, set SSID `Lab-Home`. Under **Wireless Security**, use device-supported WPA2-Personal/AES and lab-only passphrase `LabOnly-Wifi123`; save settings. Do not use this example passphrase in production.
4. Under Laptop → **Desktop → PC Wireless**, choose the SSID and connect using the same security/key. Optionally set the same SSID and key in the smartphone wireless settings.
5. On the laptop command prompt:

```text
ipconfig
ping 192.168.0.1
```

Expect the client to receive `192.168.0.100` or another available pool address, `/24` mask and gateway `192.168.0.1` via DHCP, and to ping the local gateway. Which client gets which address is not guaranteed. The initial ping can time out during ARP. With the router WAN unplugged, local ping does not prove internet access.

## 3. Lab B: WLC and lightweight AP

Build this lab as a separate topology. Use a WLC-2504 or supported WLC-PT, LAP-PT, 2960 switch, 1941 router, DHCP server, admin PC and wireless laptop. Connect all wired devices to the switch. Supply the LAP with appropriate power; if the Packet Tracer 2960 model lacks PoE, a compatible power adapter may need to be attached in the AP's **Physical** tab. Device GUIs and WLC/LAP capabilities vary by simulator version.

```text
Admin PC .10 ----+
DHCP server .5 --+-- SW1 -- WLC management .250
R1 G0/0 .1 ------+       `-- LAP ))) Laptop (DHCP)
                    192.168.10.0/24
```

| Device | IPv4 / mask | Gateway |
| --- | --- | --- |
| R1 G0/0 | `192.168.10.1 / 255.255.255.0` | — |
| DHCP server | `192.168.10.5 / 255.255.255.0` | `192.168.10.1` |
| Admin PC | `192.168.10.10 / 255.255.255.0` | `192.168.10.1` |
| WLC management | `192.168.10.250 / 255.255.255.0` | `192.168.10.1` |
| LAP and laptop | DHCP pool `.50–.149` | `192.168.10.1` |

### Router and DHCP server

On R1 CLI from user EXEC, matching the interface to the model:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.10.1 255.255.255.0
no shutdown
end
show ip interface brief
```

Give the admin PC and server their static IP/mask/gateway from the table. Under Server → **Services → DHCP**, turn the service on; set start `192.168.10.50`, mask `/24`, maximum 100 users, gateway `192.168.10.1`, and **WLC Address `192.168.10.250`** if the GUI provides it; save. Pool `.50–.149` excludes the `.5`, `.10` and `.250` static addresses. Discovery alternatives and DHCP options vary across real WLC/AP models.

### WLC, AP and client

1. Set the WLC management interface's static IP/mask/gateway from the table. Check LAP power and switch link.
2. From the admin PC try `ping 192.168.10.250`, then open the supported WLC management GUI at `https://192.168.10.250`. If an initial wizard appears, create lab-only admin credentials according to the model's instructions; never use real credentials in the lab.
3. Under the WLC **WLANs**, create and enable SSID `Lab-Campus`. If supported, set WPA2-PSK/AES and lab-only key `LabOnly-Campus123`, then apply. Do not use this key in production.
4. Check WLC/AP status to see whether the AP received a DHCP address, discovered and joined the controller. If it did not join, fix power, DHCP, discovery and management reachability; do not assume it connected.
5. On a laptop with a wireless module, use **PC Wireless** to associate with `Lab-Campus` using the same key. Verify an address in `.50–.149` and gateway with `ipconfig`, then `ping 192.168.10.1`. GUI, supported security modes and CAPWAP behavior vary by version; record actual results yourself.

## Additional lab: use WRT300N as a LAN access point

This is a **separate topology** from the home-router lab above: the WRT WAN/Internet port is not used; R1 supplies DHCP and routing. Use one router, one switch, a WRT300N, a wired PC and a wireless laptop on the same subnet. Choose cables for the model/ports.

```text
Wired PC .10 -- SW1 -- R1 G0/0 .1 (DHCP)
                 `-- WRT Ethernet 1 LAN .2 ))) Laptop DHCP
                         192.168.30.0/24
```

From R1 user EXEC:

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 ip address 192.168.30.1 255.255.255.0
 no shutdown
 exit
ip dhcp excluded-address 192.168.30.1 192.168.30.20
ip dhcp pool WIFI-LAN
 network 192.168.30.0 255.255.255.0
 default-router 192.168.30.1
 exit
end
show ip interface brief
show ip dhcp binding
```

Under WRT → **GUI → Setup**, set LAN IP `192.168.30.2/24`, **disable** its DHCP server and save. Connect R1 G0/0 and WRT **Ethernet 1 LAN** to separate switch ports; leave the WRT Internet port empty. In wireless settings save SSID `Lab-AP`, supported WPA2-Personal/AES and your own lab-only passphrase. Set PC to `192.168.30.10/24`, gateway `192.168.30.1`; equip the laptop with a compatible wireless module, connect using the same SSID/key and obtain DHCP. The `.1–.20` exclusion protects the gateway, AP and wired PC static IPs.

On the laptop run `ipconfig`, `ping 192.168.30.1`, `ping 192.168.30.10`; from the PC ping the laptop's **actual lease**. Inspect `show ip dhcp binding` on R1. If SSID is visible but IP missing, check association/security, WRT LAN port and DHCP Off, R1 pool and switch links. After saving a changed GUI address, the management URL may use the new LAN IP. This lab has no Internet; Wi-Fi association, DHCP and local ping are three separate results. WRT NAT/WAN router mode is not this lab's design. It has not been run here in Packet Tracer.

## 4. Troubleshooting

- **SSID not visible:** Check AP power, radio, WLAN enabled and AP-controller join; also inspect client range and compatible band.
- **SSID visible but cannot connect:** Check security mode, key, client capability and authentication.
- **Associated but no IP:** Check DHCP server/pool, VLAN and whether a relay is needed. This example uses one subnet, so no relay is configured.
- **IP present but gateway ping fails:** Check IP/mask/gateway, wireless-to-wired mapping, router interface and policy.
- **WLC GUI or AP join fails:** Check management IP, links, AP power, DHCP discovery and simulator model/version support. Do not treat local gateway ping as proof of internet access or a complete enterprise deployment.

## 5. Quiz

<details><summary>1. What is an SSID?</summary>

A name identifying a wireless network.
</details>
<details><summary>2. Which protocol commonly connects lightweight APs and a WLC?</summary>

CAPWAP.
</details>
<details><summary>3. Does SSID association guarantee a DHCP address?</summary>

No; association and IP configuration must be checked separately.
</details>
<details><summary>4. Which three 20 MHz channels are a common non-overlapping 2.4 GHz set?</summary>

1, 6 and 11; follow local regulations.
</details>
<details><summary>5. Should the lab key be reused in production?</summary>

No; use appropriate strong unique credentials and security policy in production.
</details>

[← Previous lesson](22-ssh-syslog-ntp.md) · [Course index](../README.md) · [Next lesson →](24-voip-ip-telephony.md)
