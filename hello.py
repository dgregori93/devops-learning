import numpy as np

machines = {
    "M001": 72,
    "M002": 85,
    "M003": 76
}

for machine, temperature in machines.items():

    print(f"Maschine {machine}: {temperature} °C")

    if temperature > 80:
        print("WARNUNG: Temperatur zu hoch!")
    else:
        print("Status: Normal")

    print("-------------------")
