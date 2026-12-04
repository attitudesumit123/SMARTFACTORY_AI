import random
import pandas as pd
from datetime import datetime

def generate_sensor_data():
    machines = ["Machine 01", "Machine 02", "Machine 03"]
    data = []

    for machine in machines:
        temperature = round(random.uniform(35, 95), 2)
        vibration = round(random.uniform(1, 10), 2)
        pressure = round(random.uniform(3, 8), 2)
        power = round(random.uniform(40, 100), 2)

        if temperature > 80 or vibration > 7:
            status = "Critical"
        elif temperature > 65 or vibration > 5:
            status = "Warning"
        else:
            status = "Normal"

        data.append({
            "Machine": machine,
            "Temperature": temperature,
            "Vibration": vibration,
            "Pressure": pressure,
            "Power": power,
            "Status": status,
            "Time": datetime.now().strftime("%H:%M:%S")
        })

    return pd.DataFrame(data)
