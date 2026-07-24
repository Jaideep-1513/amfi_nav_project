import requests
import pandas as pd
from pathlib import Path

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

if response.status_code == 200:

    data = response.json()

    print("Fund Name:", data["meta"]["scheme_name"])

    df = pd.DataFrame(data["data"])

    print(df.head())

    output = Path("data/raw/live_nav_hdfc_top100.csv")
    df.to_csv(output, index=False)

    print("CSV Saved Successfully")

else:
    print("API Error")