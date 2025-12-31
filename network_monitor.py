import time
import subprocess
from datetime import datetime

TARGETS = [
    {"name": "Local Router", "ip": "localIP"},
    {"name": "Google DNS", "ip": "8.8.8.8"},
    {"name": "Cloudflare DNS", "ip": "1.1.1.1"}
]


def check_ping(ip): # Will return True if ping is successful, False otherwise
    command = ["ping", "-c", "1", "-W", "2", ip] # Using '-c 1' to send one packet and '-W 2' to wait for 2 seconds

    response = subprocess.call(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    return response == 0

def clean_terminal():
    subprocess.call("clear", shell=True)


def main():
    print("Starting the Network Sentinel... (Press Ctrl + C to stop)")
    time.sleep(1)

    try:
        while True:
            clean_terminal()
            now = datetime.now().strftime("%H:%M:%S")
            print(f"---NETWORK STATUS: {now}---\n")
            print(f"{"DEVICE":<20} | {"IP": <15} | {"STATUS"}")
            print("-" * 50)

            for target in TARGETS:
                online = check_ping(target["ip"])

                if online:
                    status = "\033[92mOnline\033[0m"

                else:
                    status = "\033[91mOFFLINE\033[0m"
                
                print(f"{target["name"]:<20} | {target['ip']:<15} | {status}")

            print("\n------------------------------------------------------")
            print("Updating in 5 seconds...")
            time.sleep(5)

    except KeyboardInterrupt:
        print("\nSentinel stopped by the user.")

if __name__ == "__main__":
    main()


