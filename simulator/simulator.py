import json
import math
import random
import time
from datetime import datetime, timezone
from azure.iot.device import IoTHubDeviceClient, Message

CONNECTION_STRING = "HostName=YOUR_HUB.azure-devices.net;DeviceId=garment-sim-01;SharedAccessKey=YOUR_KEY"

client = IoTHubDeviceClient.create_from_connection_string(CONNECTION_STRING)

MACHINES = ["SEW-001", "SEW-002", "CUT-001", "PRESS-001"]
FABRICS = ["cotton", "denim", "polyester"]
MODES = ["idle", "production", "warmup"]

machine_state = {
    m: {"wear": random.uniform(0.0, 0.1), "overheat": False}
    for m in MACHINES
}

def generate_payload(step: int, machine_id: str) -> dict:
    s = machine_state[machine_id]

    # gradual degradation
    s["wear"] += random.uniform(0.0005, 0.002)

    rpm = random.choice([1200, 1400, 1500]) + random.randint(-15, 15)
    vibration = 0.22 + 0.04 * math.sin(step / 8) + 0.7 * s["wear"] + random.gauss(0, 0.02)
    temp = 58 + 0.02 * rpm / 10 + 6 * s["wear"] + random.gauss(0, 0.6)
    current = 3.5 + 0.0012 * rpm + 1.0 * s["wear"] + random.gauss(0, 0.08)

    if random.random() < 0.01:
        s["overheat"] = True
    if s["overheat"]:
        temp += random.uniform(6, 10)
        current += random.uniform(0.2, 0.7)
        if random.random() < 0.2:
            s["overheat"] = False

    maintenance_flag = 0
    if step > 0 and step % 900 == 0:
        s["wear"] = max(0.0, s["wear"] - 0.35)
        maintenance_flag = 1

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "machine_id": machine_id,
        "line_id": f"LINE-{random.randint(1,4):02d}",
        "machine_type": "industrial_sewing" if "SEW" in machine_id else "cutting_press",
        "fabric_type": random.choice(FABRICS),
        "operating_mode": random.choice(MODES),
        "shift": random.choice(["day", "night"]),
        "rpm": rpm,
        "current_amp": round(current, 3),
        "motor_temp_c": round(temp, 3),
        "vibration_rms": round(vibration, 4),
        "humidity_pct": round(random.uniform(45, 65), 2),
        "needle_count_per_min": random.randint(700, 1100) if "SEW" in machine_id else 0,
        "maintenance_flag": maintenance_flag
    }

def main():
    client.connect()
    step = 0
    try:
        while True:
            for machine_id in MACHINES:
                payload = generate_payload(step, machine_id)
                message = Message(json.dumps(payload))
                message.content_encoding = "utf-8"
                message.content_type = "application/json"
                client.send_message(message)
                print(payload)
            step += 1
            time.sleep(5)
    finally:
        client.shutdown()

if __name__ == "__main__":
    main()