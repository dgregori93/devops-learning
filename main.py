import os
from fastapi import FastAPI, Depends
import pandas as pd

# FastAPI-Anwendung erstellen
app = FastAPI()
APP_ENV = os.getenv("APP_ENV", "development")
def get_production_data():
    return pd.read_csv("production_data.csv")


@app.get("/")
def home():
    return {"message": "Industrial Monitoring API is running!"}


@app.get("/machines")
def get_machines(data: pd.DataFrame = Depends(get_production_data)):

    machines = []

    # Jede Maschine einzeln analysieren
    for _, row in data.iterrows():

        temperature = row["temperature"]

        # Fehlende Temperaturwerte erkennen
        if pd.isna(temperature):
            temperature = None
            status = "DATA_ERROR"

        elif temperature > 150:
            status = "WARNING"

        else:
            status = "OK"

        machines.append({
            "machine": row["machine"],
            "temperature": temperature,
            "status": status
        })

    return {"machines": machines}

@app.get("/warnings")
def get_warnings(data: pd.DataFrame = Depends(get_production_data)):

    warnings = []

    for _, row in data.iterrows():

        temperature = row["temperature"]

        if pd.notna(temperature) and temperature > 85:

            warnings.append({
                "machine": row["machine"],
                "temperature": float(temperature),
                "status": "WARNING"
            })

    return {
        "warning_count": len(warnings),
        "warnings": warnings
    }

@app.get("/summary")
def get_summary(data: pd.DataFrame = Depends(get_production_data)):

    ok_count = 0
    warning_count = 0
    error_count = 0

    for _, row in data.iterrows():

        temperature = row["temperature"]

        if pd.isna(temperature):
            error_count += 1

        elif temperature > 85:
            warning_count += 1

        else:
            ok_count += 1

    return {
        "total_machines": len(data),
        "ok_machines": ok_count,
        "warning_machines": warning_count,
        "data_errors": error_count
    }


@app.get("/pressure")
def get_pressure(data: pd.DataFrame = Depends(get_production_data)):
    machines = []

    for _, row in data.iterrows():
        pressure = row["pressure"]

        if pd.isna(pressure):
            status = "DATA_ERROR"
            pressure = None
        elif pressure > 12:
            status = "WARNING"
        else:
            status = "OK"

        machines.append({
            "machine": row["machine"],
            "pressure": pressure,
            "status": status
        })

    return {"machines": machines}

@app.get("/info")
def get_info():
    return {
        "application": "Industrial API",
        "environment": APP_ENV
    }
