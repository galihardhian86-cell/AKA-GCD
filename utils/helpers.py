import os
import pandas as pd


def simpan_hasil_csv(data, nama_file):
    """
    Menyimpan hasil eksperimen ke dalam file CSV.
    """

    folder = "results"

    # Membuat folder results jika belum tersedia
    os.makedirs(folder, exist_ok=True)

    # Membuat lokasi file
    path = os.path.join(folder, nama_file)

    # Mengubah data menjadi DataFrame
    df = pd.DataFrame(data)

    # Menyimpan ke CSV
    df.to_csv(path, index=False)

    return path