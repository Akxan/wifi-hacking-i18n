# 安全策略 · Security Policy

## 🇨🇳 中文

### 报告漏洞

**请不要在公开 Issue 中提交安全漏洞。**

如果你发现本项目存在:

- 命令注入(原项目就有,但报告新发现的依然欢迎)
- 路径穿越
- 任意代码执行
- 凭据泄露
- 其它会让用户面临风险的安全问题

请通过以下方式私下报告:

- 📧 通过 GitHub 私信 [@Akxan](https://github.com/Akxan)
- 🔒 GitHub Security Advisory:[New Advisory](https://github.com/Akxan/wifi-hacking-i18n/security/advisories/new)

### 支持的版本

| 版本 | 是否维护 |
|---|---|
| `main` 分支最新版 | ✅ |
| 原版 ankit0183/Wifi-Hacking | ❌(请上游报告) |

### 响应时间

- **24 小时内**确认收到
- **7 个自然日**给出修复时间表
- 修复后会在 [Security Advisories](https://github.com/Akxan/wifi-hacking-i18n/security/advisories) 公告并致谢报告者(如同意公开)

### 已知问题

| ID | 严重度 | 状态 |
|---|---|---|
| 命令注入(所有 `os.system("... {}".format(input))`)| 高 | **已知但未修**——属于原版设计缺陷,修复需重写为 `subprocess.run([..., shell=False])`,欢迎 PR |
| 顶层 `apt-get install` 副作用 | 中 | 已知,符合原版行为 |
| `os.system("sleep 5d")` 长睡眠 | 低 | 已知 |

---

## 🇬🇧 English

### Reporting a Vulnerability

**Please don't file security issues publicly.**

If you discover:

- Command injection (the original has them; new findings still welcome)
- Path traversal
- Arbitrary code execution
- Credential leaks
- Any other security issue putting users at risk

Please report privately via:

- 📧 GitHub DM to [@Akxan](https://github.com/Akxan)
- 🔒 GitHub Security Advisory: [New Advisory](https://github.com/Akxan/wifi-hacking-i18n/security/advisories/new)

### Supported Versions

| Version | Maintained |
|---|---|
| `main` latest | ✅ |
| Upstream ankit0183/Wifi-Hacking | ❌ (report upstream) |

### Response Time

- **Within 24 hours**: acknowledgement
- **Within 7 days**: remediation timeline
- After fix: published in [Security Advisories](https://github.com/Akxan/wifi-hacking-i18n/security/advisories) with credit to reporter (if consented)

### Known Issues

| ID | Severity | Status |
|---|---|---|
| Command injection in every `os.system("... {}".format(input))` | High | **Known, not fixed** — design flaw inherited from upstream; fix requires rewriting to `subprocess.run([..., shell=False])`, PRs welcome |
| Top-level `apt-get install` side-effect | Medium | Known, matches upstream behavior |
| `os.system("sleep 5d")` long sleep | Low | Known |

---

## 🛡️ 对用户的安全建议 · Security Advice for Users

1. **不要在生产机上运行** — 本工具会用 `apt-get install` 装大量包,且以 sudo 运行
2. **只在隔离虚拟机或 Live USB 上使用** — 建议 Kali Live USB
3. **不要把 .cap 文件、字典、PIN 提交到任何 git 仓库** — 这些可能是法律证据
4. **任何抓到的密码立即从硬盘删除** — 测试完成后用 `shred -u` 安全删除

1. **Don't run on production machines** — this installs many packages and runs as sudo
2. **Use only in isolated VMs or Live USB** — Kali Live USB recommended
3. **Never commit .cap files, wordlists, or PINs to any git repo** — these can be legal evidence
4. **Securely delete any captured passwords** — `shred -u` after testing
