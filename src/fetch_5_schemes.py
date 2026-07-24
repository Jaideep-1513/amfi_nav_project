import requests
import pandas as pd
from pathlib import Path

# Scheme names and AMFI codes
schemes = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

# Folder to save CSV files
output_folder = Path("data/raw")

for scheme_name, code in schemes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    print(f"Fetching {scheme_name}...")

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        df = pd.DataFrame(data["data"])

        filename = output_folder / f"{scheme_name}.csv"

        df.to_csv(filename, index=False)

        print(f"Saved: {filename}")

    else:
        print(f"Failed to fetch {scheme_name}")