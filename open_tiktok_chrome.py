import subprocess

url = "https://www.tiktok.com/@shiiii_loh.143/video/7672737495389490440"

def open_url():
    try:
        subprocess.run(["am", "start", "-a", "android.intent.action.VIEW", "-d", url, "com.android.chrome"], check=True)
    except subprocess.CalledProcessError:
        subprocess.run(["termux-open-url", url], check=False)

for _ in range(3):
    open_url()
