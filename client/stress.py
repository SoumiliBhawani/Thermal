import subprocess

def connect_device(device):
    subprocess.run(["adb", "connect", device])

def start_cpu_stress(device):
    subprocess.Popen([
        "adb", "-s", device,
        "shell",
        "for i in 1 2 3 4 5 6 7 8; do while true; do :; done & done"
    ])
    print("CPU stress started")

def stop_cpu_stress(device):
    subprocess.run(["adb", "-s", device, "shell", "pkill", "sh"])
    print("CPU stress stopped")
