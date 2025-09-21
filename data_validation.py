import pandas as pd

# === Step 2: Validasi Data ===
df = pd.read_csv("data_raw.csv")

# 1. Cek missing values
missing = df.isnull().sum()

# 2. Cek duplikat
duplicates = df.duplicated().sum()

# 3. Hapus baris yang semua nilainya kosong
df = df.dropna(how="all")

# 4. Hapus duplikat
df = df.drop_duplicates()

# Simpan hasil validasi
df.to_csv("data_validated.csv", index=False)

# Simpan laporan validasi
with open("validation_report.txt", "w") as f:
    f.write("=== Validation Report ===\n")
    f.write("Missing Values per Kolom:\n")
    f.write(str(missing))
    f.write("\n\nJumlah duplikat sebelum dibersihkan: " + str(duplicates))

print("Validasi Data selesai ✅")
print(f"Jumlah baris setelah validasi: {len(df)}")
print("File tersimpan sebagai data_validated.csv")
