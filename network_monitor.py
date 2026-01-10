import time
import subprocess
import re
import os
from datetime import datetime
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS

# Load environment variables
DB_URL = os.getenv("INFLUXDB_URL")
DB_TOKEN = os.getenv("INFLUXDB_TOKEN")
DB_ORG = os.getenv("INFLUXDB_ORG")
DB_BUCKET = os.getenv("INFLUXDB_BUCKET")
ROUTER_IP = os.getenv("LOCAL_IP") 

TARGETS = [
    {"name": "Local Router", "ip": ROUTER_IP},
    {"name": "Google DNS", "ip": "8.8.8.8"},
    {"name": "Cloudflare DNS", "ip": "1.1.1.1"},
    {"name": "OpenDNS Cisco", "ip": "208.67.222.222"},
    {"name": "Portal UOL", "ip": "uol.com.br"},
    {"name": "Globo", "ip": "globo.com"},
    {"name": "Terra", "ip": "terra.com.br"},
    {"name": "G1", "ip": "g1.globo.com"}
]

def check_ping(ip):
   
    command = ["ping", "-c", "1", "-W", "2", ip]
    try:
        output = subprocess.check_output(command, stderr=subprocess.STDOUT, universal_newlines=True)
        match = re.search(r'time=(\d+\.?\d*)', output)
        if match:
            return True, float(match.group(1))
        return True, 0.0
    except subprocess.CalledProcessError:
        return False, 0.0

def main():
    print("Starting the Network Sentinel V2")
    print(f"Connecting to InfluxDB in: {DB_URL}")
    time.sleep(5) 

    try:
        client = InfluxDBClient(url=DB_URL, token=DB_TOKEN, org=DB_ORG)
        write_api = client.write_api(write_options=SYNCHRONOUS)
        print("Connected to InfluxDB successfully.")
    except Exception as e:
        print(f"Failed to connect to InfluxDB, check .env\nError: {e}")
        return
    
    try:
        while True:
            now = datetime.now().strftime("%H:%M:%S")
            print(f"\n--- NETWORK STATUS: {now} ---")
            print(f"{'DEVICE':<20} | {'IP':<15} | {'STATUS'}")
            print("-" * 65)

            for target in TARGETS:
                if target["ip"] is None: 
                    continue 
                
                online, ms = check_ping(target["ip"])

                # 1. Console log
                if online:
                    status_vis = f"\033[92mONLINE ({ms}ms)\033[0m"
                    status_db = 1
                else:
                    status_vis = "\033[91mOFFLINE\033[0m"
                    status_db = 0

                print(f"{target['name']:<20} | {target['ip']:<15} | {status_vis}")

                # 2. DB persistence
                point = Point("network_latency") \
                    .tag("host", target["name"]) \
                    .tag("ip", target["ip"]) \
                    .field("latency_ms", ms) \
                    .field("status_code", status_db)
                
                try:
   
                    write_api.write(bucket=DB_BUCKET, org=DB_ORG, record=point)
                except Exception as e:
                    print(f"[DB Failure] Could not write to InfluxDB: {e}")

            print("-" * 65)
            print("Updating in 5 seconds...")
            time.sleep(5)

    except KeyboardInterrupt:
        print("Exiting Network Sentinel V2...")

if __name__ == "__main__":
    main()