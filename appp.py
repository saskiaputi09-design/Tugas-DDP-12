from pathlib import Path
import pandas as pd
import streamlit as st

st.title("Penjualan Kantin")
st.caption("Aplikasi untuk memantau penjualan kantin")

# membaca dataset dan hitung omzet penjualan
data = pd.read_csv(
    Path(__file__).with_name  ("penjualan_kantin.csv"),parse_dates=["tanggal"])

data["omzet"] = data["harga_satuan"] * data["jumlah"]

# filter di sidebar
periode = st.sidebar.date_input(
    "pilih periode tanggal",
    value=(data["tanggal"].min(), data["tanggal"].max())
)

if len(periode) != 2:
    st.info("silahkan pilih periode tanggal yang valid.")
    st.stop()

data = data[data.tanggal.dt.date.between(periode[0], periode[1])]

if data.empty:
    st.warning("tidak ada data penjualan pada periode ini.")
    st.stop()

# dua metrik utama: omzet dan jumlah penjualan
kolom1, kolom2 = st.columns(2)
omzet = f"RP {data['omzet'].sum():,.0f}".replace(",",".")

kolom1.metric("Omzet penjualan", omzet)
kolom2.metric("Jumlah penjualan", f"{data['jumlah'].sum()} unit")

# grafik dan tabel penjualan
st.subheader("Omzet per hari")
st.line_chart(data.groupby("tanggal")["omzet"].sum())

st.subheader("Rincian Penjualan")
st.dataframe(data, hide_index=True)
