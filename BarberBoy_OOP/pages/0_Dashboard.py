import streamlit as st
import pandas as pd
from datetime import datetime
from data_manager import BarberShopDB

db = BarberShopDB()

df_res = db.get_reservasi()
df_lay = db.get_layanan()
df_pel = db.get_pelanggan()
df_trans = db.get_transaksi()

st.title("Dashboard BarberBoy")

if not df_trans.empty:
    df_trans['Tanggal'] = pd.to_datetime(df_trans['Tanggal'])
    today = datetime.now()
    ptotal = df_trans['Total'].sum()
    pbulan = df_trans[(df_trans['Tanggal'].dt.month == today.month) & (df_trans['Tanggal'].dt.year == today.year)]['Total'].sum()
    phari = df_trans[df_trans['Tanggal'].dt.date == today.date()]['Total'].sum()
else:
    ptotal = pbulan = phari = 0

st.subheader("Ringkasan Pendapatan")
c1, c2, c3 = st.columns(3)
c1.metric("Pendapatan Hari Ini", f"Rp {phari:,}")
c2.metric("Pendapatan Bulan Ini", f"Rp {pbulan:,}")
c3.metric("Total Pendapatan", f"Rp {ptotal:,}")

st.markdown("---")
c1, c2, c3 = st.columns(3)
c1.metric("Antrean", len(df_res[df_res['Status'] == 'Belum Selesai']))
c2.metric("Layanan", len(df_lay))
c3.metric("Pelanggan", len(df_pel))
