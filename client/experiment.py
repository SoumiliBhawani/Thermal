import time
from stress import connect_device, start_cpu_stress, stop_cpu_stress
from monitor import push_metrics
from bt_test import run_bt_test
from config import DEVICE_IP, DEVICE_ID

connect_device(DEVICE_IP)

print("Running baseline tests...")
for i in range(5):
    push_metrics()
    run_bt_test(force_fail=False)
    time.sleep(5)

print("Starting stress...")
start_cpu_stress(DEVICE_ID)
time.sleep(60)

print("Running stress tests...")
for i in range(5):
    push_metrics()
    run_bt_test(force_fail=False)
    time.sleep(5)

print("Stopping stress...")
stop_cpu_stress(DEVICE_ID)

print("Execution complete.")
