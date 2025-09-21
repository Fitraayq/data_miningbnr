import pandas as pd

# === Step 4: Analisis Data ===
df = pd.read_csv("data_integration.csv")

# Statistik deskriptif
desc = df.describe(include="all")

# Analisis khusus jika ada kolom "Sales" atau "Revenue"
if "sales" in df.columns:
    total_sales = df["sales"].sum()
    avg_sales = df["sales"].mean()
    print(f"Total Sales: {total_sales}")
    print(f"Rata-rata Sales: {avg_sales}")

# Simpan hasil analisis ke file
desc.to_csv("data_analysis.csv")

print("Analisis Data selesai ✅")
print("File tersimpan sebagai data_analysis.csv")
