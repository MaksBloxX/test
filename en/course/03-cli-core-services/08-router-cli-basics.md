Language: [বাংলায় পড়ুন](../../../course/03-cli-core-services/08-router-cli-basics.md) | **English**

# 08. Cisco Router CLI and the First LAN Lab

**Module:** 03 — Cisco CLI and Core Services  
**Time:** About 75 minutes  
**Prerequisites:** [VLSM Subnetting](../02-ipv4-subnetting/07-vlsm-subnetting.md)  
**Lab file:** [Router CLI basics `.pkt`](../../../labs/pkt/labs/lesson-01-router-cli-basics.pkt); alternatively build the topology below.

## Learning objectives

- Recognize the main IOS CLI modes and prompts.
- Assign an IP address to a router interface and enable it.
- Set PC addresses and default gateways and test LAN communication.
- Inspect the running configuration and save it to startup configuration.
- Identify common interface, cable and IP problems.

## 1. CLI modes and prompts

The prompt indicates which mode the Cisco IOS CLI is in and which commands it accepts. The prompts below are examples, not part of the commands.

```text
Router>                 User EXEC: limited checks
Router#                 Privileged EXEC: show, ping and save
Router(config)#         Global configuration: hostname and more
Router(config-if)#      Interface configuration: interface IP and state
```

`enable` moves from user EXEC to privileged EXEC. `configure terminal` opens global configuration; `interface gigabitEthernet 0/0` selects an interface. `exit` moves back one level, while `end` returns from configuration to privileged EXEC. Changing the router `hostname` changes the prompt.

Many IOS commands accept unambiguous prefixes, such as `conf t` or `copy run start`. Available abbreviations can depend on IOS version and context; use the full command if ambiguous. `?` displays help for the current mode. The lab below uses full commands for clarity.

## 2. Topology and address plan

In Packet Tracer, use a Cisco 1941 router, a 2960 switch and two PCs. Interface names may differ for other models.

```text
                    R1 G0/0
                 192.168.1.1/24
                        |
                  SW1 Gigabit0/1
                    /         \
               Fa0/1           Fa0/2
                PC0             PC1
           192.168.1.2     192.168.1.3
```

| Device | Port | IPv4 / mask | Gateway |
| --- | --- | --- | --- |
| R1 | G0/0 | `192.168.1.1 / 255.255.255.0` | Not applicable |
| PC0 | FastEthernet0 | `192.168.1.2 / 255.255.255.0` | `192.168.1.1` |
| PC1 | FastEthernet0 | `192.168.1.3 / 255.255.255.0` | `192.168.1.1` |

Use copper straight-through cables to connect PC0 → switch Fa0/1, PC1 → switch Fa0/2 and router G0/0 → switch Gigabit0/1. Allow time for switch ports to become active.

## 3. Step-by-step configuration

1. Open the router **CLI**. If the initial configuration dialog appears, enter `no` and press Enter; then locate the user EXEC prompt.
2. Run the following commands in order on the router CLI. Match the interface name to your device.

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
ip address 192.168.1.1 255.255.255.0
no shutdown
end
```

`ip address` sets the interface address and mask; `no shutdown` enables an administratively disabled interface. The link may still be down if the cable or other endpoint has a problem.

3. Set IP, mask and gateway on PC0 and PC1 under **Desktop → IP Configuration**, using the table.
4. Save the router configuration from privileged EXEC mode:

```text
copy running-config startup-config
```

Accept the default if prompted to confirm the destination filename. The running configuration is currently active; startup configuration is saved for the next boot. Behavior and storage models can differ across simulators and hardware.

## 4. Verification and packet flow

In privileged EXEC mode on the router CLI:

```text
show ip interface brief
show running-config
show ip route
```

Expect G0/0 to show IP `192.168.1.1` and status/protocol `up/up` in `show ip interface brief`. When the interface is active, `show ip route` should show the connected `192.168.1.0/24` route. Exact output varies by model and version.

On PC0 under **Desktop → Command Prompt**:

```text
ipconfig
ping 192.168.1.1
ping 192.168.1.3
```

Expect replies to both pings; the first packet can time out during ARP resolution, so retry. PC0 → PC1 traffic in the same subnet travels locally through the switch; this ping does not require the router. A default gateway is needed to reach other subnets, but this lab does not configure another network or an internet route.

### Troubleshooting

- **Administratively down:** Check `no shutdown` on the correct router interface.
- **Down/down:** Check cable, port, the other endpoint's power and switch link status.
- **Router ping works, PC ping fails:** Check PC IP/mask, duplicate addresses, cable and switch port.
- **PC-to-PC works, gateway fails:** Check the router interface IP and state.
- Entering commands alone does not prove success; inspect output and ping results yourself. Do not modify real equipment without permission.

## Additional lab: distinguish running and startup configurations

Bring up the router lab above and save a **separate isolated simulator copy**. First inspect `show running-config` and `show startup-config` on R1; if startup is missing or the baseline is unknown, first save your correct baseline using `copy running-config startup-config` and accept the default filename. Do not share sensitive configuration publicly.

**Only in the lab**, temporarily change the hostname without saving:

```text
enable
configure terminal
hostname TEMP-R1
end
show running-config
show startup-config
```

Expect `hostname TEMP-R1` in running configuration and `hostname R1` in the previously saved startup configuration. The prompt changes too; prompts are not part of the commands. Support/format for `show startup-config` can vary by model. Saving the Packet Tracer project file and saving IOS startup configuration are separate actions.

No reload is needed: use `configure terminal` → `hostname R1` → `end` in the lab CLI to restore the **running** hostname, then inspect both configurations again. Do not run `copy running-config startup-config` until you confirm the correct baseline is restored; otherwise the wrong configuration becomes startup. Do not perform this controlled exercise in production. The simulator has not been run here.

## 5. Quiz

<details><summary>1. What modes do `Router>` and `Router#` indicate?</summary>

User EXEC and privileged EXEC respectively.
</details>
<details><summary>2. Which command helps enable an administratively disabled interface?</summary>

`no shutdown` in that interface's configuration mode.
</details>
<details><summary>3. Which command saves the active configuration for the next boot?</summary>

`copy running-config startup-config` in privileged EXEC.
</details>
<details><summary>4. Is a router essential for ping between two PCs in one subnet?</summary>

No; correctly addressed hosts on the same VLAN with working switch links communicate locally.
</details>
<details><summary>5. Which command shows interface IPs and brief status?</summary>

`show ip interface brief` in privileged EXEC.
</details>

[← Previous lesson](../02-ipv4-subnetting/07-vlsm-subnetting.md) · [Course index](../README.md) · [Next lesson →](09-dhcp-dora.md)
