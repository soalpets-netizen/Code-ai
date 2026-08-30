import subprocess
import sys

url = "https://www.tiktok.com/@shiiii_loh.143/video/7672737495389490440"

try:
    subprocess.run(["am", "start", "-a", "android.intent.action.VIEW", "-d", url, "com.android.chrome"], check=True)
except subprocess.CalledProcessError:
    subprocess.run(["termux-open-url", url], check=False)
