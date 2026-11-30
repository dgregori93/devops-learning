import pandas as pd

data = pd.read_csv("production_data.csv")

print("\n=== DATENSTRUKTUR ===")
data.info()

print("\n=== STATISTISCHE AUSWERTUNG ===")
print(data.describe())

print("Fehlende Werte:")
print(data.isnull().sum())
missing_rows = data[data["temperature"].isnull()]

print("\nMaschinen mit fehlender Temperatur:")
print(missing_rows[["machine", "temperature"]].to_string(index=False))


critical_machines = data[data["temperature"] > 80]


print("=== Produktions-Warnbericht ===")
print(f"Analysierte Maschinen: {len(data)}")
print(f"Kritische Maschinen: {len(critical_machines)}")

print("\nKritische Maschinen:")
print(critical_machines[["machine", "temperature"]].to_string(index=False))

# Warnbericht speichern
critical_machines.to_csv("warning_report.csv", index=False)

print("\nWarnbericht wurde gespeichert: warning_report.csv")

if len(missing_rows) > 0:
    print("\nDATENQUALITAETSWARNUNG:")
    print(f"{len(missing_rows)} Maschine(n) haben keinen Temperaturwert.")
else:
    print("\nDatenqualitaet OK: Keine fehlenden Temperaturwerte.")

# Auffällige Temperaturen erkennen
unusual_machines = data[data["temperature"] > 85]

print("\n=== AUFFAELLIGE MASCHINEN ===")

if len(unusual_machines) > 0:
    print(unusual_machines[["machine", "temperature"]])
else:
    print("Keine auffälligen Temperaturen gefunden.")

# Statistische Ausreißererkennung mit IQR

temperature = data["temperature"].dropna()

Q1 = temperature.quantile(0.25)
Q3 = temperature.quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = data[
    (data["temperature"] < lower_limit) |
    (data["temperature"] > upper_limit)
]

print("\n=== IQR AUSREISSERERKENNUNG ===")
print(f"Q1: {Q1}")
print(f"Q3: {Q3}")
print(f"IQR: {IQR}")
print(f"Obergrenze: {upper_limit}")

print("\nErkannte Ausreißer:")
print(outliers[["machine", "temperature"]])

print("\n=== VERGLEICH DER VERFAHREN ===")

print(f"Technisch auffällige Maschinen: {len(unusual_machines)}")
print(f"Statistische Ausreißer: {len(outliers)}")
