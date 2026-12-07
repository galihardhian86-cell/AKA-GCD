
from data.dataset import baca_dataset

print("=== PENGUJIAN DATASET ===")

# Membaca dataset
data = baca_dataset()

# Menampilkan jumlah siswa
print("Jumlah siswa:", len(data))

# Menampilkan 5 data pertama
print("\n5 Data Siswa Pertama:")

for i, siswa in enumerate(data[:5], start=1):
    print(f"Siswa {i}: {siswa}")

