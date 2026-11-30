import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Jika menggunakan file dataset asli (500 baris), gunakan:
# df = pd.read_csv("wholesale_customers_b2b.csv")

sample_rows = [
    [1, 9768, 10283, 9900, 3850, 3876, 3368, "Restoran", 0],
    [2, 14225, 3422, 4700, 9669, 1766, 6506, "Toko Kelontong", 2],
    [3, 17362, 12955, 20146, 7059, 12883, 5437, "Toko Kelontong", 3],
    [4, 8742, 9166, 4811, 3825, 5006, 3035, "Kafe", 0],
    [5, 4924, 3008, 1986, 1513, 1253, 966, "Kafe", 1],
    [6, 2631, 2834, 3795, 2493, 1189, 1108, "Supermarket", 1],
    [7, 521, 2332, 2611, 2201, 1288, 1961, "Kafe", 1],
    [8, 16467, 3048, 3566, 9144, 1021, 9527, "Restoran", 2],
    [9, 9565, 6205, 3941, 6706, 4670, 3401, "Supermarket", 0],
    [10, 9186, 12819, 16440, 8430, 4831, 5866, "Restoran", 3],
    [11, 2180, 3071, 1368, 2714, 838, 1649, "Distributor", 1],
    [12, 10458, 1837, 3937, 12387, 1356, 7882, "Supermarket", 2],
    [13, 18464, 11281, 10198, 5734, 10127, 5267, "Kafe", 3],
    [14, 2565, 2380, 3043, 772, 1461, 1212, "Toko Kelontong", 1],
    [15, 5964, 2376, 2080, 1818, 1566, 1210, "Supermarket", 1],
    [16, 4192, 3498, 2810, 1857, 1825, 1341, "Restoran", 1],
    [17, 3027, 2549, 4142, 694, 1196, 928, "Kafe", 1],
    [18, 9584, 4740, 4878, 4732, 4562, 1416, "Supermarket", 0],
    [19, 8982, 9589, 8154, 3531, 6903, 3404, "Toko Kelontong", 0],
    [20, 1992, 3167, 3533, 1669, 969, 1378, "Restoran", 1]
]

columns = [
    "Customer_ID", "Fresh", "Milk", "Grocery",
    "Frozen", "Detergents_Paper", "Delicassen", "Customer_Type", "Cluster"
]

df = pd.DataFrame(sample_rows, columns=columns)

features = ["Fresh", "Milk", "Grocery", "Frozen", "Detergents_Paper", "Delicassen"]

print("=" * 60)
print("DATA WHOLESALE CUSTOMER B2B")
print("=" * 60)
print(df.head(10).to_string())

print(f"\nJumlah data: {len(df)}")
print(f"Jumlah kolom: {df.shape[1]}")

print("\n" + "=" * 60)
print("INFORMASI DATASET")
print("=" * 60)
print(df.info())

print("\nJumlah data kosong:")
print(df.isnull().sum())

print("\n" + "=" * 60)
print("STATISTIK DESKRIPTIF")
print("=" * 60)
print(df[features].describe().to_string())

scaler = StandardScaler()
scaled_data = scaler.fit_transform(df[features])
df_scaled = pd.DataFrame(scaled_data, columns=features)

print("\nData setelah standardisasi:")
print(df_scaled.head(5).to_string())

kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
df["Cluster_KMeans"] = kmeans.fit_predict(df_scaled)

cluster_summary = df.groupby("Cluster")[features].mean()
cluster_summary["Jumlah_Customer"] = df.groupby("Cluster")["Customer_ID"].count()
cluster_summary["Total_Belanja"] = cluster_summary[features].sum(axis=1).round(2)

print("\n" + "=" * 60)
print("JUMLAH CUSTOMER SETIAP CLUSTER")
print("=" * 60)
print(cluster_summary["Jumlah_Customer"].to_string())

print("\n" + "=" * 60)
print("RATA-RATA BELANJA SETIAP CLUSTER")
print("=" * 60)
print(cluster_summary[features].to_string())

print("\n" + "=" * 60)
print("RATA-RATA TOTAL BELANJA PER CLUSTER")
print("=" * 60)
print(cluster_summary[["Total_Belanja"]].to_string())