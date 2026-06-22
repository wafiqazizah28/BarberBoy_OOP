import streamlit as st
import pandas as pd
import uuid
from datetime import datetime
from data_manager import BarberShopDB

db = BarberShopDB()
st.title("Booking")

df = db.get_reservasi()
st.dataframe(df, use_container_width=True)

t = st.radio("Tindakan", ["Reservasi Baru", "Selesaikan", "Edit", "Hapus"], horizontal=True)
if t == "Reservasi Baru":
    with st.form("add"):
        n = st.text_input("Nama")
        j = st.time_input("Jam")
        lay_list = db.get_layanan()['Nama Layanan'].tolist()
        lay = st.selectbox("Layanan", lay_list if lay_list else ["Kosong"])
        if st.form_submit_button("Buat"):
            if lay != "Kosong" and n:
                k = "RES-" + str(uuid.uuid4())[:4].upper()
                df = pd.concat([df, pd.DataFrame([{'Kode': k, 'Nama Pelanggan': n, 'Jam': str(j), 'Layanan': lay, 'Status': 'Belum Selesai'}])])
                db.save_reservasi(df)
                st.rerun()
elif t == "Selesaikan":
    bs = df[df['Status']=='Belum Selesai']
    if not bs.empty:
        with st.form("done"):
            sel = st.selectbox("Kode", bs['Kode'] + " - " + bs['Nama Pelanggan'])
            if st.form_submit_button("Update Status"):
                kode = sel.split(" - ")[0]
                df.loc[df['Kode']==kode, 'Status'] = 'Selesai'
                db.save_reservasi(df)
                st.rerun()
elif t == "Edit":
    if not df.empty:
        with st.form("edit"):
            sel = st.selectbox("Pilih", df['Kode'] + " - " + df['Nama Pelanggan'])
            kode = sel.split(" - ")[0]
            data = df[df['Kode'] == kode].iloc[0]
            n_baru = st.text_input("Nama", value=data['Nama Pelanggan'])
            try:
                val_jam = datetime.strptime(str(data['Jam']), "%H:%M:%S").time()
            except:
                val_jam = datetime.now().time()
            j_baru = st.time_input("Jam", value=val_jam)
            lay_list = db.get_layanan()['Nama Layanan'].tolist()
            idx = lay_list.index(data['Layanan']) if data['Layanan'] in lay_list else 0
            l_baru = st.selectbox("Layanan", lay_list, index=idx)
            s_baru = st.selectbox("Status", ["Belum Selesai", "Selesai"], index=0 if data['Status']=='Belum Selesai' else 1)
            
            if st.form_submit_button("Update"):
                row = df.index[df['Kode'] == kode][0]
                df.at[row, 'Nama Pelanggan'] = n_baru
                df.at[row, 'Jam'] = str(j_baru)
                df.at[row, 'Layanan'] = l_baru
                df.at[row, 'Status'] = s_baru
                db.save_reservasi(df)
                st.rerun()
elif t == "Hapus":
    if not df.empty:
        with st.form("del"):
            sel = st.selectbox("Pilih", df['Kode'] + " - " + df['Nama Pelanggan'])
            if st.form_submit_button("Hapus"):
                kode = sel.split(" - ")[0]
                df = df[df['Kode'] != kode]
                db.save_reservasi(df)
                st.rerun()
