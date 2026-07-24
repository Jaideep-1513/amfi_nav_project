import os

file_path = "data/raw/02_nav_history.csv"

print("Checking file...")

if os.path.exists(file_path):
    print("✅ File exists")
    print("File size:", os.path.getsize(file_path), "bytes")
else:
    print("❌ File not found")