import pandas as pd


def check_temperature(temperature):
    if pd.isna(temperature):
        return "DATA_ERROR"
    elif temperature > 85:
        return "WARNING"
    else:
        return "OK"


def analyze_production_data(data):
    ok_count = 0
    warning_count = 0
    error_count = 0

    for index, row in data.iterrows():
        status = check_temperature(row["temperature"])

        print(f'{row["machine"]}: {status}')

        if status == "OK":
            ok_count += 1
        elif status == "WARNING":
            warning_count += 1
        else:
            error_count += 1

    print("\n=== ZUSAMMENFASSUNG ===")
    print(f"Maschinen OK: {ok_count}")
    print(f"Temperaturwarnungen: {warning_count}")
    print(f"Datenfehler: {error_count}")


def main():
    data = pd.read_csv("production_data.csv")

    print("=== INDUSTRIAL MONITORING ===")
    analyze_production_data(data)


if __name__ == "__main__":
    main()
