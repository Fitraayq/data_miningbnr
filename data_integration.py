import pandas as pd

# === Step 3: Integrasi Data ===
df = pd.read_csv("data_validated.csv")

# Normalisasi nama kolom (hapus spasi, huruf kecil semua)
df.columns = df.columns.str.strip().str.replace(" ", "_").str.lower()

# Contoh integrasi: jika ada lebih dari 1 sheet atau file, bisa digabung
# (Untuk dataset ini hanya 1 file, jadi hanya disiapkan transformasi)

# Simpan hasil integrasi
df.to_csv("data_integration.csv", index=False)

print("Integrasi Data selesai ✅")
print(f"Jumlah baris setelah integrasi: {len(df)}")
print("File tersimpan sebagai data_integration.csv")
