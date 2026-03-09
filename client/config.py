import subprocess
SERVER_URL = "http://localhost:8100"
API_KEY = "supersecretkey"

def get_device_info():
   output = subprocess.check_output(["adb", "devices"], text=True)
   lines = output.strip().split("\n")
   for line in lines[1:]:
       if "device" in line:
           device_id = line.split()[0]
           # Case 1: WiFi connection (IP:PORT)
           if ":" in device_id:
               device_ip = device_id.split(":")[0]
           # Case 2: USB connection (serial number)
           else:
               try:
                   ip_output = subprocess.check_output(
                       ["adb", "-s", device_id, "shell", "ip", "route"],
                       text=True
                   )
                   # extract IP
                   for part in ip_output.split():
                       if part.count(".") == 3:
                           device_ip = part
                           break
                   else:
                       device_ip = "UNKNOWN"
               except:
                   device_ip = "UNKNOWN"
           return device_id, device_ip
   raise Exception("No Android device found")

DEVICE_ID, DEVICE_IP = get_device_info()
