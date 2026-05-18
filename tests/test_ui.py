"""
Wifi-Hacking.py 菜单 / 翻译层的自动化测试。

设计:
- mock 掉 os.system → 不真实执行任何 shell 命令(macOS / CI 都能跑)
- mock 掉 input → 预设输入序列
- 捕获 stdout 验证菜单内容、语言切换、错误处理

跑:python3 tests/test_ui.py
"""
import os
import sys
import io
import contextlib
import pathlib

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
WH_PATH = REPO_ROOT / "Wifi-Hacking.py"


def make_runner(inputs):
    """跑一次 Wifi-Hacking.py,返回 (stdout 文本, 被调用的 shell 命令列表)。"""
    captured = io.StringIO()
    exec_log = []

    def fake_system(cmd):
        exec_log.append(cmd)
        return 0

    inputs_iter = iter(inputs)

    def fake_input(prompt=""):
        try:
            v = next(inputs_iter)
        except StopIteration:
            v = "00"
        return v

    def fake_exit(*a, **kw):
        raise SystemExit(0)

    real_system = os.system
    os.system = fake_system

    src = WH_PATH.read_text(encoding="utf-8")
    g = {
        "__name__": "__main__",
        "__file__": str(WH_PATH),
        "exit": fake_exit,
        "quit": fake_exit,
        "input": fake_input,
    }
    try:
        with contextlib.redirect_stdout(captured), contextlib.redirect_stderr(captured):
            exec(compile(src, str(WH_PATH), "exec"), g)
    except SystemExit:
        pass
    finally:
        os.system = real_system
    return captured.getvalue(), exec_log


def assert_test(name, inputs, must_contain=(), must_not_contain=(), shell_must_contain=()):
    out, log = make_runner(inputs)
    log_str = " ".join(log)
    missing = [s for s in must_contain if s not in out]
    extra = [s for s in must_not_contain if s in out]
    shell_missing = [s for s in shell_must_contain if s not in log_str]
    ok = not (missing or extra or shell_missing)
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}")
    if not ok:
        if missing:
            print(f"  缺失输出: {missing}")
        if extra:
            print(f"  不应出现: {extra}")
        if shell_missing:
            print(f"  缺失 shell: {shell_missing}")
            print(f"  实际 log: {log}")
        print(f"  输出前 600 字符:\n  {out[:600]!r}")
    return ok


def main():
    print("=" * 60)
    print("Wifi-Hacking.py UI / i18n 测试")
    print("=" * 60)

    results = []

    results.append(assert_test(
        "默认进入中文菜单",
        inputs=["00"],
        must_contain=["开启监听模式", "关闭监听模式", "扫描网络",
                      "切换语言", "[当前: 中文]"],
    ))

    results.append(assert_test(
        "L 切到英文 → 菜单变英文",
        inputs=["L", "00"],
        must_contain=["Start monitor mode", "Switched to English",
                      "[Current: English]"],
    ))

    results.append(assert_test(
        "L 两次 → 回到中文",
        inputs=["L", "L", "00"],
        must_contain=["已切换到中文", "[当前: 中文]", "开启监听模式"],
    ))

    results.append(assert_test(
        "小写 l 也能触发切换",
        inputs=["l", "00"],
        must_contain=["Switched to English"],
    ))

    results.append(assert_test(
        "非法输入显示「未找到」不崩",
        inputs=["abc", "00"],
        must_contain=["未找到"],
    ))

    results.append(assert_test(
        "0 → 中文 about",
        inputs=["0"],
        must_contain=["你好", "4nk17", "Instagram"],
    ))

    results.append(assert_test(
        "英文模式 + 0 → 英文 about",
        inputs=["L", "0"],
        must_contain=["Hi.", "Ethical Hacker", "Bug Bounty"],
    ))

    results.append(assert_test(
        "选项 11 + interface → 正确拼出 airodump 命令",
        inputs=["11", "wlan0mon", "00"],
        must_contain=["请输入网卡接口"],
        shell_must_contain=["airodump-ng -M --wps wlan0mon"],
    ))

    results.append(assert_test(
        "选项 1 + interface → 正确拼出 airmon-ng start",
        inputs=["1", "wlan0", "00"],
        shell_must_contain=["airmon-ng start wlan0", "airmon-ng check kill"],
    ))

    results.append(assert_test(
        "英文模式下选项 11 提示是英文",
        inputs=["L", "11", "wlan0mon", "00"],
        must_contain=["Enter the interface"],
        shell_must_contain=["airodump-ng -M --wps wlan0mon"],
    ))

    print("=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"通过 {passed}/{total}")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
