import pandas as pd

# Load the datasets
fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

# Remove rows with missing AMFI codes
fund_master = fund_master.dropna(subset=["amfi_code"])
nav_history = nav_history.dropna(subset=["amfi_code"])

# Convert AMFI codes to integers
fund_master["amfi_code"] = fund_master["amfi_code"].astype(int)
nav_history["amfi_code"] = nav_history["amfi_code"].astype(int)

# Get unique AMFI codes
fund_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

# Find missing codes
missing_codes = fund_codes - nav_codes

print("=" * 50)
print("AMFI CODE VALIDATION")
print("=" * 50)

if len(missing_codes) == 0:
    print("✅ All AMFI codes are valid.")
else:
    print("❌ Missing AMFI Codes:")
    for code in missing_codes:
        scheme = fund_master.loc[
            fund_master["amfi_code"] == code, "scheme_name"
        ].values[0]
        print(f"AMFI Code: {code} | Scheme: {scheme}")