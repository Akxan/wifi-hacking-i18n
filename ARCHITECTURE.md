# 架构文档 · Architecture

> 本文档同时包含中文与 English 版本。English version is at the bottom of each section.

---

## 1. 模块总览 · Module Overview

```mermaid
flowchart TB
    subgraph UI["UI 层 · UI Layer"]
        Main["Wifi-Hacking.py · intro&#40;&#41;"]
        Wire["子菜单 wire&#40;&#41; · install tools"]
    end

    subgraph I18N["国际化层 · i18n Layer"]
        LANG["LANG 全局变量<br/>'zh' / 'en'"]
        STRINGS["STRINGS dict<br/>34 keys × 2 langs"]
        TFUNC["t&#40;key, *args&#41; 函数"]
    end

    subgraph Adapter["命令拼装层 · Shell Adapter"]
        Format["str.format&#40;user_input&#41;"]
        Sys["os.system&#40;cmd&#41;"]
    end

    subgraph External["外部工具 · External Tools (Kali)"]
        Mon["airmon-ng"]
        Dump["airodump-ng"]
        Reply["aireplay-ng"]
        Crack["aircrack-ng"]
        Crunch["crunch"]
        Reaver["reaver"]
        Bully["bully"]
        Pixie["pixiewps"]
        Wifite["wifite"]
    end

    subgraph HW["硬件层 · Hardware Layer"]
        Drv["Linux mac80211 / nl80211"]
        NIC["WiFi NIC<br/>Monitor + Injection"]
        Air["📡 802.11 空中接口"]
    end

    Main --> Wire
    Main --> TFUNC
    TFUNC --> LANG
    TFUNC --> STRINGS
    Main --> Format
    Format --> Sys
    Sys --> External
    External --> Drv
    Drv --> NIC
    NIC -.RF.- Air

    style I18N fill:#fff4cc
    style HW fill:#ffd6d6
    style External fill:#d6f0ff
```

**关键设计要点 / Key Design Notes**:

- UI 层只负责"提示 + 读输入 + 拼字符串",**不做任何网络逻辑**
- i18n 层是**纯查表**——`t(key)` 根据 `LANG` 返回字符串,失败回退英文
- 所有"破解能力"全部来自外部 Kali 工具,本项目只是**编排器(orchestrator)**
- 80% 的功能受限于硬件层的物理射频能力

---

## 2. 主控流程 · Main Control Flow

```mermaid
stateDiagram-v2
    [*] --> Install: import 时执行<br/>apt-get install ...
    Install --> Menu: clear + 打印 banner

    Menu --> ReadInput: 读 stdin

    ReadInput --> LangSwitch: 输入 L/l
    LangSwitch --> Menu: 切换 LANG 后重绘

    ReadInput --> About: 输入 0
    About --> [*]: quit&#40;&#41;

    ReadInput --> Exit: 输入 00
    Exit --> [*]: exit&#40;&#41;

    ReadInput --> ParseInt: 其它
    ParseInt --> NotFound: ValueError
    NotFound --> Menu: 显示"未找到"再绘菜单

    ParseInt --> Branch1_11: 1~11
    Branch1_11 --> Menu: 大部分递归回 intro&#40;&#41;
    Branch1_11 --> [*]: 6/7/8 含 exit&#40;&#41;
```

---

## 3. 选项功能映射 · Feature Mapping

| 输入 | 中文菜单 | 拼出的 Shell 命令(简化) | 攻击类型 |
|---|---|---|---|
| 1 | 开启监听模式 | `airmon-ng start <if> && airmon-ng check kill` | 准备 |
| 2 | 关闭监听模式 | `airmon-ng stop <if>` | 准备 |
| 3 | 扫描网络 | `airodump-ng <if> -M` | 被动侦察 |
| 4 | 抓取握手包 | `airodump-ng ... -w <p> \| xterm -e aireplay-ng -0 ...` | 主动 Deauth |
| 5 | 安装工具 | `apt-get install <tool>` × 32 | 准备 |
| 6 | rockyou 字典 | `aircrack-ng <hs> -w /usr/share/wordlists/rockyou.txt` | 离线字典 |
| 7 | 自定义字典 | `aircrack-ng <hs> -w <wl>` | 离线字典 |
| 8 | 无字典 | `crunch <m> <M> <chars> \| aircrack-ng <hs> -e <ssid> -w-` | 离线暴力 |
| 9 | 生成字典 | `crunch <m> <M> <chars> -o <out>` | 工具 |
| 10 | WPS | `reaver` / `bully` / `pixiewps` / `wifite` | WPS / Pixie |
| 11 | WPS 扫描 | `airodump-ng -M --wps <if>` | 被动侦察 |
| L | 切换语言 | (无 shell 调用) | i18n |

---

## 4. WPA2 4-Way Handshake 时序图 · Sequence Diagram

> 这是**整个攻击链的核心**。理解它就理解了为什么"抓握手包"+"字典攻击"是 WPA2-PSK 的标准攻击模式。

```mermaid
sequenceDiagram
    autonumber
    participant STA as 客户端 STA
    participant AP as 路由器 AP
    participant ATK as 攻击者 (monitor mode)

    Note over STA,AP: 双方已知 PSK 和 SSID<br/>PMK = PBKDF2-SHA1&#40;PSK, SSID, 4096, 256&#41;

    AP->>STA: M1: EAPOL-Key (ANonce)
    Note right of AP: ANonce 是 AP 生成的随机数<br/>明文传输

    STA->>STA: 生成 SNonce<br/>派生 PTK
    STA->>AP: M2: EAPOL-Key (SNonce + MIC)
    Note left of STA: PTK = PRF-512&#40;PMK,<br/>"Pairwise key expansion",<br/>min/max&#40;mac, nonce&#41;&#41;<br/>MIC = HMAC-SHA1&#40;KCK, M2&#41;

    AP->>AP: 用相同 PMK 派生 PTK<br/>验证 MIC
    AP->>STA: M3: EAPOL-Key (GTK + MIC)
    STA->>AP: M4: EAPOL-Key (ACK + MIC)

    Note over STA,AP: 握手完成<br/>开始用 TK 加密通信

    rect rgba(255,200,200,0.3)
        ATK-->>AP: 5. 嗅探到全部 4 帧<br/>提取 ANonce, SNonce, MACs, MIC
        Note right of ATK: 此时攻击者知道<br/>一切除了 PSK
    end

    Note over ATK: 离线对每个候选密码:<br/>PMK_i = PBKDF2&#40;pwd_i, SSID, 4096, 256&#41;<br/>PTK_i 推 KCK_i<br/>MIC_i = HMAC-SHA1&#40;KCK_i, M2&#41;<br/>if MIC_i == 抓到的 MIC: 命中!
```

---

## 5. 密码学派生链 · Cryptographic Derivation

```mermaid
flowchart LR
    PSK["WiFi 密码 PSK<br/>(用户输入)"]
    SSID["SSID<br/>(网络名)"]
    PSK & SSID --> PBKDF2["PBKDF2-HMAC-SHA1<br/>iter=4096<br/>dkLen=256"]
    PBKDF2 --> PMK["PMK (256 bit)"]

    AMAC["AP MAC"]
    SMAC["STA MAC"]
    ANonce["ANonce<br/>(M1)"]
    SNonce["SNonce<br/>(M2)"]

    PMK & AMAC & SMAC & ANonce & SNonce --> PRF["PRF-512<br/>'Pairwise key expansion'"]
    PRF --> PTK["PTK (512 bit)"]
    PTK --> KCK["KCK (128 bit)<br/>EAPOL 完整性"]
    PTK --> KEK["KEK (128 bit)<br/>密钥加密"]
    PTK --> TK["TK (128 bit)<br/>数据加密"]

    KCK & M2["EAPOL M2 帧"] --> HMAC["HMAC-SHA1"]
    HMAC --> MIC["MIC (128 bit)<br/>→ 抓包中可见"]

    style PSK fill:#fff4cc
    style PMK fill:#ffe5b4
    style PTK fill:#ffd6d6
    style MIC fill:#cce5ff
```

**为什么 WPA2 强密码就安全?**

- PBKDF2 故意慢:4096 轮 SHA1,单核 CPU 大约 **1k~5k pwd/s**
- rockyou.txt(1400 万词)需要 **数小时**
- 12 位随机大小写数字密码 = 62^12 ≈ 3.2 × 10^21 种组合 = **宇宙年龄量级**

**GPU 加速能改变吗?**

- hashcat `-m 22000` + RTX 4090 ≈ **2 百万 pwd/s**
- 仍然算不动 12 位完全随机密码,但 **8 位** 字母数字密码大概 1 天破完

---

## 6. WPS PIN 暴力的致命缺陷 · WPS PIN Brute-Force

WPS 的"按按钮配对"功能用 8 位十进制 PIN,理论 **10⁸ = 1 亿**。但协议设计 fail:

```mermaid
flowchart LR
    Total["8 位 PIN<br/>10⁸ = 100,000,000"] --> CheckBit["第 8 位是校验位<br/>10⁷ = 10,000,000"]
    CheckBit --> Split["协议分段校验"]

    Split --> First["前 4 位:<br/>M4 消息单独校验<br/>10⁴ = 10,000"]
    Split --> Last["后 3 位:<br/>M6 消息单独校验<br/>10³ = 1,000"]

    First & Last --> Sum["总尝试上限<br/>10,000 + 1,000<br/>= 11,000"]
    Sum --> Result["几小时 ~ 几天<br/>(reaver / bully)"]

    style Total fill:#cce5ff
    style Sum fill:#ffd6d6
    style Result fill:#ffcccc
```

---

## 7. Pixie Dust 攻击 · Offline WPS PIN Recovery

```mermaid
sequenceDiagram
    participant ATK as 攻击者
    participant AP as 弱 PRNG AP<br/>(Ralink/Broadcom/Realtek 旧)

    ATK->>AP: WPS M1 请求
    AP->>ATK: M1: PKE, E-Hash1, E-Hash2, AuthKey
    ATK->>AP: M3 请求
    AP->>ATK: M3: PKR, ...

    Note over ATK: 关键:E-S1, E-S2 由弱 PRNG 生成<br/>种子熵不足 (有时只有几秒级)

    rect rgba(255,200,200,0.3)
        ATK->>ATK: 1. 暴力枚举 PRNG 种子<br/>2. 算出 E-S1, E-S2<br/>3. 反推 PIN<br/>(全离线,几秒~几分钟)
    end

    ATK->>AP: 一次合法 WPS 协商<br/>用正确 PIN
    AP->>ATK: M7: PSK (WiFi 密码明文!)
```

**影响范围**: 2018 年之前的家用路由器大量中招。打补丁后无效。

---

## 8. Deauth 注入与 802.11w · Deauthentication Injection

```mermaid
sequenceDiagram
    participant ATK as 攻击者 (monitor)
    participant STA as 客户端
    participant AP as 路由器

    Note over STA,AP: 已连接,正常通信

    rect rgba(255,200,200,0.3)
        ATK->>STA: 伪造 Deauth 帧<br/>源 MAC = AP MAC<br/>reason = 7
    end

    STA->>STA: 误以为被 AP 踢出
    STA->>AP: 自动重新关联

    rect rgba(204,229,255,0.5)
        Note over STA,AP: 重连触发完整 4-Way Handshake
        ATK-->>STA: 嗅探 M1~M4
        ATK-->>AP: 嗅探 M1~M4
    end

    Note over ATK: 拿到了!可以走离线字典攻击
```

**防御 / Defense**: **802.11w MFP** (Management Frame Protection) —— 把 Deauth/Disassoc 帧也用 IGTK 签名认证。**WPA3 强制开启 MFP**,所以这种攻击对 WPA3 网络**无效**。

---

## 9. 文件结构 · File Layout

```
wifi-hacking-i18n/
├── Wifi-Hacking.py         # 主脚本(双语菜单 + 命令拼装)
├── __init__.py             # Anvil 残留(不用)
├── anvil.yaml              # Anvil 残留(不用)
├── README.md               # 中文 README
├── README.en.md            # English README
├── ARCHITECTURE.md         # 本文件
├── CONTRIBUTING.md         # 贡献指南
├── SECURITY.md             # 安全策略
├── DISCLAIMER.md           # 法律免责声明
├── LICENSE                 # GPL v3
├── .gitignore
└── Snapshots/              # 原版截图
    └── *.png
```

---

## 10. 测试 · Tests

UI 层有 8 个自动化测试覆盖:

- 默认中文菜单渲染
- `L` 切换中→英
- 双 `L` 切换英→中→英(状态保持)
- 小写 `l` 也能触发
- 非法输入(`abc`)走 not_found 不崩
- `0` → 中文 about
- `L` + `0` → 英文 about
- 选项 11 + interface 参数 → 正确拼出 `airodump-ng -M --wps wlan0mon`

测试设计上 mock 掉 `os.system`,所以**不需要真实 Kali 环境**也能验证 UI 逻辑。
