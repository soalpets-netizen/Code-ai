import subprocess
import time
import shutil

url = "https://www.tiktok.com/@shiiii_loh.143/video/7672737495389490440"
package = "com.zhiliaoapp.musically.go"

def run_cmd(cmd):
    try:
        subprocess.run(cmd, check=False)
    except FileNotFoundError:
        pass

def tap_like():
    tap_cmds = [
        ["/system/bin/input", "tap", "960", "1350"],
        ["termux-touch", "960", "1350"],
        ["adb", "shell", "input", "tap", "960", "1350"],
    ]
    for cmd in tap_cmds:
        if shutil.which(cmd[0]) or cmd[0].startswith("/"):
            run_cmd(cmd)
            break

for i in range(3):
    try:
        subprocess.run(
            ["am", "start", "-a", "android.intent.action.VIEW", "-d", url, package],
            check=True
        )
    except subprocess.CalledProcessError:
        subprocess.run(["termux-open-url", url], check=False)
    
    time.sleep(5)
    tap_like()
    time.sleep(1)
