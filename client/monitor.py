import subprocess
import requests
from datetime import datetime, UTC
from config import SERVER_URL, DEVICE_ID, API_KEY



def get_temperature():
    output = subprocess.check_output([
        "adb", "-s", DEVICE_ID,
        "shell", "dumpsys", "battery"
    ], text=True)
    temp=0
    for line in output.splitlines():
        if "temperature" in line.lower():
            value=line.split(":")[1].strip()
            temp=int(value)/10.0
            break
    return temp


def get_thermal_state():
    output = subprocess.check_output(
        ["adb", "-s", DEVICE_ID, "shell", "dumpsys thermalservice"],
        text=True
    )
    if "SEVERE" in output:
        return "SEVERE"
    if "CRITICAL" in output:
        return "CRITICAL"
    return "NORMAL"
def get_cpu_usage():
    try:
        output = subprocess.check_output(
            ["adb", "shell", "dumpsys cpuinfo | grep TOTAL"],
            shell=True
        ).decode()

        return float(output.split("%")[0])

    except:
        return 0

def push_metrics():

    payload = {
        "device_id": DEVICE_ID,
        "temperature": get_temperature(),
        "cpu_usage": get_cpu_usage(),   # ADD THIS
        "thermal_state": get_thermal_state(),
        "timestamp": datetime.now(UTC).isoformat()
    }

    headers = {
        "x-api-key": API_KEY
    }

    response = requests.post(
        url=f"{SERVER_URL}/metrics",
        json=payload,
        headers=headers
    )

    print("Server response:", response.status_code, response.text)