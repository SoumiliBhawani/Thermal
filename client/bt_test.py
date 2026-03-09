import subprocess
import uuid
import requests
from datetime import datetime, UTC
from config import SERVER_URL, DEVICE_ID, API_KEY

def run_bt_test(force_fail=False):
    run_id = str(uuid.uuid4())
    start = datetime.now(UTC)

    if force_fail:
        subprocess.run(["adb", "-s", DEVICE_ID, "shell", "svc bluetooth disable"])
        result = "FAIL"
    else:
        subprocess.run(["adb", "-s", DEVICE_ID, "shell", "svc bluetooth enable"])
        result = "PASS"

    end = datetime.now(UTC)

    payload = {
        "run_id": run_id,
        "device_id": DEVICE_ID,
        "result": result,
        "start_ts": start.isoformat(),
        "end_ts": end.isoformat()
    }

    headers = {"x-api-key": API_KEY}

    requests.post(
        f"{SERVER_URL}/bt_result",
        json=payload,
        headers=headers
    )
