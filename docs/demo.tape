# VHS tape for wifi-hacking-i18n bilingual demo
# 编译: vhs docs/demo.tape  →  生成 docs/demo.gif

Output docs/demo.gif

Set Shell "bash"
Set FontSize 13
Set Width 1100
Set Height 780
Set Theme "Dracula"
Set TypingSpeed 80ms
Set PlaybackSpeed 1.0

# 启动
Hide
Type "clear && python3 docs/demo_wrapper.py"
Enter
Sleep 1500ms
Show

# 默认中文菜单停留
Sleep 4s

# 切换到英文
Type "L"
Sleep 500ms
Enter
Sleep 3s

# 切换回中文
Type "L"
Sleep 500ms
Enter
Sleep 2500ms

# 演示非法输入
Type "abc"
Sleep 500ms
Enter
Sleep 2500ms

# 退出
Type "00"
Sleep 500ms
Enter
Sleep 1s
