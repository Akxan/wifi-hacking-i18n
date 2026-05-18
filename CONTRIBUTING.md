# 贡献指南 · Contributing

> 欢迎贡献!Welcome contributions!

---

## 🌐 中文 · Chinese

### 如何贡献

1. **Fork** 本仓库
2. 创建特性分支:`git checkout -b feature/your-feature`
3. 提交修改:`git commit -m "feat: 添加日语翻译"`
4. 推送到你的 fork:`git push origin feature/your-feature`
5. 在 GitHub 上发起 **Pull Request**

### 特别欢迎的贡献类型

| 类型 | 示例 |
|---|---|
| **新语言翻译** | 在 `Wifi-Hacking.py` 的 `STRINGS` dict 给每个 key 添加 `"ja"`, `"ko"`, `"es"` 等 |
| **Bug 修复** | 原版有多处命令注入、菜单不一致等问题 |
| **代码现代化** | 用 `subprocess.run(args=[...], shell=False)` 替换 `os.system()` |
| **GPU 破解集成** | 添加 hashcat (`-m 22000`) 支持 |
| **WPA3 SAE 分析** | 讨论 / PoC,但不需要可运行的攻击代码 |
| **文档增强** | Mermaid 图、协议讲解、测试用例 |

### 添加新语言的最小步骤

1. 在 `STRINGS` 字典的每个 key 下添加新的语言键,例如日语:

```python
"installing_tools": {
    "zh": "\n正在安装所需工具\n",
    "en": "\nInstalling Needed Tools\n",
    "ja": "\n必要なツールをインストール中\n",   # ← 新增
},
```

2. 更新主菜单切换逻辑(可选,如果支持 3+ 种语言)
3. 在 README.md 致谢部分添加你的名字
4. 在 PR description 中确认所有 34 个 key 都翻译完成

### 代码风格

- Python 3.6+ 兼容
- 保持原文件结构,**不要引入新依赖**
- 翻译保持自然,**不要逐字直译**
- 提交信息使用 [Conventional Commits](https://www.conventionalcommits.org/):
  - `feat:` 新功能
  - `fix:` Bug 修复
  - `docs:` 文档
  - `i18n:` 翻译
  - `test:` 测试

### 不接受的 PR

- 添加新的攻击功能(本项目只是教育性编排器,不扩展攻击面)
- 移除免责声明 / 法律警告
- 移除原作者署名
- 提交 `.cap` / wordlist / 已知密码等敏感数据

---

## 🌐 English

### How to contribute

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "feat: add Japanese translation"`
4. Push to your fork: `git push origin feature/your-feature`
5. Open a **Pull Request**

### Especially welcome

| Type | Example |
|---|---|
| **New language translation** | Add `"ja"`, `"ko"`, `"es"` keys to every entry in the `STRINGS` dict |
| **Bug fixes** | The original has multiple command-injection issues and menu inconsistencies |
| **Code modernization** | Replace `os.system()` with `subprocess.run(args=[...], shell=False)` |
| **GPU cracking** | Add hashcat (`-m 22000`) integration |
| **WPA3 SAE analysis** | Discussion / PoC welcome, but no runnable attack code |
| **Docs** | Mermaid diagrams, protocol writeups, more tests |

### Adding a new language — minimum steps

1. Add the new language key under every entry in `STRINGS`, e.g. Japanese:

```python
"installing_tools": {
    "zh": "\n正在安装所需工具\n",
    "en": "\nInstalling Needed Tools\n",
    "ja": "\n必要なツールをインストール中\n",   # ← new
},
```

2. Update the toggle logic if you support 3+ languages
3. Add your name to the Credits section of README
4. Confirm in your PR description that all 34 keys are translated

### Code style

- Python 3.6+ compatible
- Keep the file structure; **don't introduce new dependencies**
- Translate naturally, **don't word-for-word**
- Use [Conventional Commits](https://www.conventionalcommits.org/):
  - `feat:` new feature
  - `fix:` bug fix
  - `docs:` documentation
  - `i18n:` translations
  - `test:` tests

### PRs we won't accept

- Adding new attack capabilities (this project is an educational orchestrator, not an expanded attack surface)
- Removing the disclaimer / legal warnings
- Removing original author credit
- Committing `.cap` / wordlists / known passwords / any sensitive data

---

## 🐛 报告 Bug · Reporting Bugs

请在 [Issues](https://github.com/Akxan/wifi-hacking-i18n/issues) 提交,包含:

- 操作系统(Kali / Parrot / Ubuntu 版本)
- Python 版本(`python3 --version`)
- 复现步骤(具体输入了什么)
- 错误信息(完整 traceback)

Please file at [Issues](https://github.com/Akxan/wifi-hacking-i18n/issues) including:

- Your OS (Kali / Parrot / Ubuntu version)
- Python version (`python3 --version`)
- Steps to reproduce (exact input)
- Error message (full traceback)
