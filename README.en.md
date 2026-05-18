<div align="center">

# Wifi-Hacking-i18n

### Bilingual (Chinese / English) WiFi Penetration Testing CLI Toolkit

**Menu-driven wireless security auditing tool for Kali / Parrot / BlackArch**

[![CI](https://github.com/Akxan/wifi-hacking-i18n/actions/workflows/test.yml/badge.svg)](https://github.com/Akxan/wifi-hacking-i18n/actions/workflows/test.yml)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Python](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/platform-Kali%20%7C%20Parrot%20%7C%20Ubuntu-green.svg)](#-requirements)
[![i18n](https://img.shields.io/badge/i18n-中文%20%7C%20English-orange.svg)](#-language-switching)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**English · [中文](README.md) · [Architecture](ARCHITECTURE.md) · [Security](SECURITY.md) · [Disclaimer](DISCLAIMER.md)**

![demo](docs/demo.gif)

</div>

---

## 📖 About

**Wifi-Hacking-i18n** is a **fully bilingual fork** of the classic open-source tool [`ankit0183/Wifi-Hacking`](https://github.com/ankit0183/Wifi-Hacking). On top of preserving all original functionality, it adds:

- ✅ **Complete Chinese / English interface** — all menus, prompts, and sub-menus are fully bilingual
- ✅ **Runtime language switching** — press `L` in the main menu to toggle between languages instantly
- ✅ **Multiple original-version bug fixes** — illegal-input crash, unreachable `var == 00`, `L`-input ValueError, etc.
- ✅ **Visualized architecture documentation** — complete Mermaid module diagrams, flow charts, and a WPA2 4-Way Handshake protocol sequence diagram
- ✅ **Education-first** — protocol theory, cryptographic derivation chain, and attack boundary explanations included

> 📚 Want to truly understand WPA2 4-Way Handshake, PBKDF2-SHA1 derivation, the 11000-try upper bound on WPS PIN brute-force, and Pixie Dust offline attack? Read **[ARCHITECTURE.md](ARCHITECTURE.md)**.

---

## ⚠️ Disclaimer — Read Before Use

This tool is **only for**:

- Networks **you own**
- Penetration tests with **written authorization**
- CTF competitions / security education / academic research

**Unauthorized** network attacks constitute **computer crime** in most jurisdictions (e.g., the U.S. CFAA, U.K. CMA, China's Cybersecurity Law). The developers and maintainers **assume no liability** for any misuse.

See [DISCLAIMER.md](DISCLAIMER.md) for full text.

---

## ✨ Features

| # | Feature | Underlying Tool | Attack Type |
|---|---|---|---|
| 1 | Start monitor mode | `airmon-ng start` | Preparation |
| 2 | Stop monitor mode | `airmon-ng stop` | Preparation |
| 3 | Scan networks | `airodump-ng` | Passive recon |
| 4 | Capture handshake | `airodump-ng` + `aireplay-ng -0` | Active deauth |
| 5 | Install wireless tools | `apt-get install` | Preparation |
| 6 | Crack with rockyou.txt | `aircrack-ng -w` | Offline dictionary |
| 7 | Crack with custom wordlist | `aircrack-ng -w` | Offline dictionary |
| 8 | No-wordlist crack (crunch live) | `crunch \| aircrack-ng -w-` | Offline bruteforce |
| 9 | Generate wordlist | `crunch -o` | Utility |
| 10 | WPS attacks | `reaver` / `bully` / `pixiewps` / `wifite` | WPS PIN / Pixie Dust |
| 11 | Scan WPS networks | `airodump-ng --wps` | Passive recon |
| **L** | **Toggle Chinese / English** | — | **Added in this fork** |

---

## 🌐 Language Switching

In the main menu, enter **`L`** (case-insensitive) to switch instantly:

```
(L)  切换语言 / Switch Language    [Current: English]
                ↓ press L
(L)  切换语言 / Switch Language    [当前: 中文]
```

The setting is held in memory and **resets to Chinese on next launch**. To change the default, edit the top of `Wifi-Hacking.py`:

```python
LANG = "zh"  # change to "en" to default to English
```

---

## 🔧 Requirements

### Hardware (critical!)

> ⚠️ **80% of this tool's functionality is gated by physical wireless NIC capabilities**, not software.

| Component | Requirement |
|---|---|
| **NIC chipset** | Must support **Monitor Mode + Packet Injection** |
| **Recommended chips** | Atheros AR9271 / Ralink RT3070 / Realtek RTL8812AU / MediaTek MT7612U |
| **Recommended products** | Alfa AWUS036NHA / Alfa AWUS036ACH / TP-Link TL-WN722N **v1** |
| **Won't work** | Cloud VPS / servers / most laptop built-in NICs / native Windows |

### Software

- **OS**: Kali Linux / Parrot OS / BlackArch / Ubuntu 20.04+ / Kali NetHunter / Termux (rooted)
- **Python**: 3.6+
- **Dependencies** (auto-installed via `apt-get`): `aircrack-ng`, `crunch`, `reaver`, `pixiewps`, `bully`, `wifite`, `xterm`, `wordlists`

---

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/Akxan/wifi-hacking-i18n.git
cd wifi-hacking-i18n

# 2. Run directly (sudo required; dependencies auto-install)
sudo python3 Wifi-Hacking.py

# 3. In the main menu:
#    - Enter 1 to start monitor mode
#    - Enter L to toggle Chinese / English
#    - Enter 00 to exit
```

---

## 🏗️ Architecture Overview

```mermaid
flowchart TB
    User([User]) -->|stdin| Menu[Menu Parser<br/>intro&#40;&#41;]
    Menu -->|t&#40;key&#41;| I18N[(STRINGS table<br/>34 keys × bilingual)]
    Menu -->|os.system| Shell[Shell Command Builder]

    Shell --> A[airmon-ng<br/>monitor mode]
    Shell --> B[airodump-ng<br/>capture/scan]
    Shell --> C[aireplay-ng<br/>deauth injection]
    Shell --> D[aircrack-ng<br/>offline crack]
    Shell --> E[crunch<br/>wordlist gen]
    Shell --> F[reaver / bully<br/>WPS PIN brute]
    Shell --> G[pixiewps<br/>Pixie Dust]

    A & B & C -.->|Monitor Mode| NIC[(Physical WiFi NIC<br/>injection-capable)]
    NIC -.->|802.11 frames| AP[(Target AP)]

    style I18N fill:#fff4cc
    style NIC fill:#ffcccc
    style AP fill:#cce5ff
```

For the complete module dependency graph, protocol sequence diagrams, and cryptographic derivation chain see **[ARCHITECTURE.md](ARCHITECTURE.md)**.

---

## 📊 Compared to Upstream

| Aspect | Upstream ankit0183 | This fork wifi-hacking-i18n |
|---|---|---|
| UI Language | English only | **Chinese + English, runtime switchable** |
| Translation keys | 0 | **34** |
| Illegal input handling | `int(input())` crashes | **try/except + not_found branch** |
| `L` character handling | Crashes (`int("L")` ValueError) | **Triggers language switch** |
| `var == 00` branch | Unreachable (`00 == 0`) | **String match, reachable** |
| Architecture docs | None | **Complete Mermaid diagrams + protocol explanation** |
| Star History | None | **Integrated** |
| Tests | None | **8 automated UI / i18n tests** |

---

## 📈 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=Akxan/wifi-hacking-i18n&type=Date)](https://star-history.com/#Akxan/wifi-hacking-i18n&Date)

---

## 🤝 Contributing

PRs welcome! Especially:

- Translations into other languages (Japanese / Korean / Spanish / etc.) — just add a new language key in the `STRINGS` dict
- Replace `os.system` with `subprocess.run` (eliminate command injection)
- Add hashcat (`-m 22000`) integration for GPU-accelerated cracking
- WPA3 SAE protocol support discussion

See [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 🙏 Credits

- **Original author**: [Ankit Kanojiya (@ankit0183)](https://github.com/ankit0183) — created the original [`Wifi-Hacking`](https://github.com/ankit0183/Wifi-Hacking) tool
- **Bilingual fork maintainer**: [@Akxan](https://github.com/Akxan)
- **Underlying tools**: Aircrack-NG team, Tactical Network Solutions (Reaver), Wiire (Pixiewps)

Licensed under **GNU GPL v3** — derivative works must remain open source. See [LICENSE](LICENSE).

---

## 🔗 References

- 📘 [Aircrack-NG Documentation](https://www.aircrack-ng.org/documentation.html)
- 📘 [Hashcat WPA Mode 22000](https://hashcat.net/wiki/doku.php?id=cracking_wpawpa2)
- 📘 [IEEE 802.11 Standard](https://standards.ieee.org/standard/802_11-2020.html)
- 📘 [WPS Vulnerability Disclosure (US-CERT VU#723755)](https://www.kb.cert.org/vuls/id/723755)

---

<div align="center">

**🔐 Privacy & Security matter. Use this tool responsibly. 🔐**

</div>
