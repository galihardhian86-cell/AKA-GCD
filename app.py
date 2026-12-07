
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from data.dataset import baca_dataset
from experiments.benchmark import (
    jalankan_benchmark,
    benchmark_ukuran_input
)
from utils.helpers import simpan_hasil_csv


# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="GCD Algorithm Analyzer",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# JUDUL APLIKASI
# ==========================================

st.title("📊 GCD Algorithm Analyzer")

st.write(
    "Aplikasi untuk menganalisis dan membandingkan "
    "algoritma GCD Iteratif dan Rekursif."
)

st.divider()


# ==========================================
# MEMBACA DATASET
# ==========================================

try:
    data = baca_dataset()
    st.success(
        f"Dataset berhasil dibaca: {len(data)} siswa"
    )

except FileNotFoundError:
    st.error(
        "File dataset tidak ditemukan. "
        "Pastikan StudentsPerformance.csv berada "
        "di folder dataset."
    )
    st.stop()

except (KeyError, ValueError) as error:
    st.error(f"Format dataset bermasalah: {error}")
    st.stop()


# ==========================================
# INPUT PENGGUNA
# ==========================================

st.subheader("Pengaturan Pengujian")

algoritma = st.selectbox(
    "Pilih algoritma:",
    [
        "Keduanya",
        "GCD Iteratif",
        "GCD Rekursif"
    ]
)

jumlah_data = st.slider(
    "Jumlah data siswa yang diproses:",
    min_value=10,
    max_value=len(data),
    value=min(100, len(data)),
    step=10
)

st.write(
    f"Jumlah data yang akan diproses: "
    f"**{jumlah_data} siswa**"
)


# ==========================================
# MENJALANKAN BENCHMARK DATASET
# ==========================================

if st.button(
    "Jalankan Pengujian",
    type="primary"
):

    data_uji = data[:jumlah_data]

    hasil = jalankan_benchmark(data_uji)

    # Simpan hasil agar tidak hilang saat rerun
    st.session_state["hasil_benchmark"] = hasil
    st.session_state["jumlah_data_benchmark"] = jumlah_data
    st.session_state["algoritma_benchmark"] = algoritma


# ==========================================
# MENAMPILKAN HASIL BENCHMARK DATASET
# ==========================================

if "hasil_benchmark" in st.session_state:

    hasil = st.session_state["hasil_benchmark"]
    jumlah_data_hasil = st.session_state[
        "jumlah_data_benchmark"
    ]
    algoritma_hasil = st.session_state[
        "algoritma_benchmark"
    ]

    st.divider()
    st.subheader("Hasil Pengujian")

    # --------------------------------------
    # MENAMPILKAN HASIL BERDASARKAN PILIHAN
    # --------------------------------------

    if algoritma_hasil == "GCD Iteratif":

        st.write("Hasil algoritma GCD Iteratif")

        st.metric(
            "Waktu Eksekusi",
            f"{hasil['waktu_iteratif']:.8f} detik"
        )

    elif algoritma_hasil == "GCD Rekursif":

        st.write("Hasil algoritma GCD Rekursif")

        st.metric(
            "Waktu Eksekusi",
            f"{hasil['waktu_rekursif']:.8f} detik"
        )

    else:

        st.write("Hasil kedua algoritma")

        kolom1, kolom2 = st.columns(2)

        with kolom1:
            st.metric(
                "GCD Iteratif",
                f"{hasil['waktu_iteratif']:.8f} detik"
            )

        with kolom2:
            st.metric(
                "GCD Rekursif",
                f"{hasil['waktu_rekursif']:.8f} detik"
            )

    # --------------------------------------
    # TABEL PERBANDINGAN
    # --------------------------------------

    st.subheader("Tabel Perbandingan Waktu")

    tabel = pd.DataFrame({
        "Algoritma": [
            "GCD Iteratif",
            "GCD Rekursif"
        ],
        "Jumlah Data": [
            jumlah_data_hasil,
            jumlah_data_hasil
        ],
        "Waktu Eksekusi (detik)": [
            hasil["waktu_iteratif"],
            hasil["waktu_rekursif"]
        ]
    })

    st.dataframe(
        tabel,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------
    # GRAFIK PERBANDINGAN
    # --------------------------------------

    st.subheader("Grafik Perbandingan Waktu")

    fig, ax = plt.subplots()

    ax.bar(
        tabel["Algoritma"],
        tabel["Waktu Eksekusi (detik)"]
    )

    ax.set_title(
        "Perbandingan Waktu Eksekusi GCD"
    )
    ax.set_xlabel("Algoritma")
    ax.set_ylabel("Waktu (detik)")

    st.pyplot(fig)
    plt.close(fig)

    # --------------------------------------
    # VALIDASI HASIL
    # --------------------------------------

    st.subheader("Validasi Hasil")

    if hasil["hasil_iteratif"] == hasil["hasil_rekursif"]:

        st.success(
            "Hasil kedua algoritma sama. "
            "Keduanya menghasilkan perhitungan GCD "
            "yang konsisten."
        )

    else:

        st.error(
            "Hasil kedua algoritma berbeda. "
            "Periksa kembali implementasi algoritma."
        )

    # --------------------------------------
    # MENYIMPAN HASIL BENCHMARK
    # --------------------------------------

    if st.button("Simpan Hasil Benchmark Dataset"):

        path = simpan_hasil_csv(
            tabel.to_dict(orient="records"),
            "hasil_benchmark_dataset.csv"
        )

        st.success(
            f"Hasil berhasil disimpan: {path}"
        )


# ==========================================
# EKSPERIMEN KOMPLEKSITAS GCD
# ==========================================

st.divider()

st.header("Eksperimen Kompleksitas GCD")

st.write(
    "Pengujian waktu eksekusi berdasarkan ukuran "
    "bilangan yang diproses oleh algoritma GCD."
)

tingkat_input = st.multiselect(
    "Pilih tingkat ukuran input:",
    options=[
        10, 20, 30, 40,
        50, 60, 70, 80
    ],
    default=[
        10, 20, 30,
        40, 50, 60
    ]
)


# ==========================================
# MENJALANKAN EKSPERIMEN KOMPLEKSITAS
# ==========================================

if st.button(
    "Jalankan Eksperimen Kompleksitas"
):

    if not tingkat_input:

        st.warning(
            "Pilih minimal satu tingkat input."
        )

    else:

        hasil_kompleksitas = benchmark_ukuran_input(
            tingkat_input
        )

        st.session_state[
            "hasil_kompleksitas"
        ] = hasil_kompleksitas


# ==========================================
# MENAMPILKAN HASIL EKSPERIMEN KOMPLEKSITAS
# ==========================================

if "hasil_kompleksitas" in st.session_state:

    hasil_kompleksitas = st.session_state[
        "hasil_kompleksitas"
    ]

    st.subheader("Tabel Hasil Eksperimen")

    tabel_kompleksitas = pd.DataFrame(
        hasil_kompleksitas
    )

    st.dataframe(
        tabel_kompleksitas,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------
    # GRAFIK KOMPLEKSITAS
    # --------------------------------------

    st.subheader(
        "Grafik Kompleksitas Algoritma"
    )

    fig, ax = plt.subplots()

    ax.plot(
        tabel_kompleksitas["ukuran_bilangan"],
        tabel_kompleksitas["waktu_iteratif"],
        marker="o",
        label="GCD Iteratif"
    )

    ax.plot(
        tabel_kompleksitas["ukuran_bilangan"],
        tabel_kompleksitas["waktu_rekursif"],
        marker="o",
        label="GCD Rekursif"
    )

    ax.set_title(
        "Perbandingan Kompleksitas GCD"
    )
    ax.set_xlabel(
        "Ukuran Bilangan (Digit)"
    )
    ax.set_ylabel(
        "Waktu Eksekusi (detik)"
    )

    ax.legend()
    ax.grid(True)

    st.pyplot(fig)
    plt.close(fig)

    # --------------------------------------
    # VALIDASI HASIL KOMPLEKSITAS
    # --------------------------------------

    st.subheader(
        "Validasi Hasil Eksperimen"
    )

    semua_sama = all(
        baris["hasil_iteratif"] == baris["hasil_rekursif"]
        for baris in hasil_kompleksitas
    )

    if semua_sama:

        st.success(
            "Seluruh pengujian menghasilkan nilai GCD "
            "yang sama antara algoritma iteratif "
            "dan rekursif."
        )

    else:

        st.error(
            "Terdapat hasil GCD yang berbeda "
            "pada pengujian."
        )

    # --------------------------------------
    # MENYIMPAN HASIL KOMPLEKSITAS
    # --------------------------------------

    if st.button(
        "Simpan Hasil Eksperimen Kompleksitas"
    ):

        path = simpan_hasil_csv(
            hasil_kompleksitas,
            "hasil_eksperimen_kompleksitas.csv"
        )

        st.success(
            f"Hasil berhasil disimpan: {path}"
        )
