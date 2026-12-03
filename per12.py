import streamlit as st
import pandas as pd
from datetime import date

st.title("📊💸Pengeluaran Uang Bulanan")
file = st.sidebar.file_uploader(
    "Unggah CSV", type="csv")

if file is not None:
    df = pd.read_csv(file)
    kota = st.sidebar.selectbox("Pilih Kota", df['Kota'].unique())
    data = df[df['Kota'] == kota]

    kol1, kol2, kol3, kol4 = st.columns(4)
    kol1.metric("Jumlah Pengeluaran", len(data))
    kol2.metric("Pengeluaran Tertinggi", round(data["Total_Pengeluaran_IDR"].max(), 1))
    kol3.metric("Pengeluaran Terendah", round(data["Total_Pengeluaran_IDR"].min(), 1))
    kol4.metric("Rata-rata Pengeluaran", round(data["Total_Pengeluaran_IDR"].mean(), 1))

    tab1, tab2 = st.tabs(["Tabel", "Grafik"])
    tab1.dataframe(data)
    tab2.bar_chart(data, x="ID_Mahasiswa", y="Total_Pengeluaran_IDR")

else:
    st.info("Unggah CSV data pengeluaran mahasiswa")