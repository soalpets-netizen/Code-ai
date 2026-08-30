import subprocess
import time

url = "https://www.tiktok.com/@shiiii_loh.143/video/7672737495389490440"

for i in range(3):
    try:
        subprocess.run(["am", "start", "-a", "android.intent.action.VIEW", "-d", url, "com.zhiliaoapp.musically.go"], check=True)
    except subprocess.CalledProcessError:
        subprocess.run(["termux-open-url", url], check=False)
    
    time.sleep(5)
    
    try:
        subprocess.run(["input", "tap", "960", "1350"], check=False)
    except subprocess.CalledProcessError:
        pass
    
    time.sleep(1)
