"""
仅用于 VHS demo 录制 / Only for VHS demo recording.

把 Wifi-Hacking.py 的所有 os.system 调用 mock 掉,让 demo 干净、快速、
没有 apt-get install 噪音、没有几秒的 sleep。运行真实功能请直接用
sudo python3 Wifi-Hacking.py。
"""
import os
import pathlib

REAL_SYSTEM = os.system


def _quiet_system(cmd):
    # 在 demo 录制环境下,所有外部命令都跳过
    return 0


os.system = _quiet_system

WH = pathlib.Path(__file__).resolve().parent.parent / "Wifi-Hacking.py"
exec(compile(WH.read_text(encoding="utf-8"), str(WH), "exec"), {"__name__": "__main__"})
