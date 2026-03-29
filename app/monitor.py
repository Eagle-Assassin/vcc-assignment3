import psutil
import time
from nginx_updater import update_nginx

THRESHOLD = 75
CHECK_INTERVAL = 50

last_state = None

def get_cpu():
    return psutil.cpu_percent(interval=1)

while True:
    cpu = get_cpu()
    print(f"CPU Usage: {cpu}%")

    if cpu > THRESHOLD:
        state = "high"
    else:
        state = "normal"

    # Change only if state changes
    if state != last_state:
        if state == "high":
            print("⚡ High CPU → Adding Azure LB")
            update_nginx(use_azure=True)
        else:
            print("✅ CPU Normal → Local only")
            update_nginx(use_azure=False)

        last_state = state

    time.sleep(CHECK_INTERVAL)
