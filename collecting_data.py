import pandas as pd

# === Step 1: Collecting Data ===
# Baca file Excel asli
file_path = "International-sale-Report.xlsx"
df = pd.read_excel(file_path)

# Simpan ke format CSV agar lebih standar
df.to_csv("data_raw.csv", index=False)

print("Collecting Data selesai ✅")
print(f"Jumlah baris: {len(df)}")
print("File tersimpan sebagai data_raw.csv")
