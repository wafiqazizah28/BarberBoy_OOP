import streamlit as st
import pandas as pd
import uuid
from data_manager import BarberShopDB

db = BarberShopDB()
st.title("Data Pelanggan")

df = db.get_pelanggan()
st.dataframe(df, use_container_width=True)

t = st.radio("Tindakan", ["Tambah", "Edit", "Hapus"], horizontal=True)
if t == "Tambah":
    with st.form("add"):
        n = st.text_input("Nama")
        k = st.text_input("Kontak")
        if st.form_submit_button("Simpan"):
            id_pel = "PLG-" + str(uuid.uuid4())[:4].upper()
            df = pd.concat([df, pd.DataFrame([{'ID': id_pel, 'Nama Pelanggan': n, 'Kontak': k}])])
            db.save_pelanggan(df)
            st.rerun()
elif t == "Edit":
    if not df.empty:
        with st.form("edit"):
            sel = st.selectbox("Pilih", df['ID'] + " - " + df['Nama Pelanggan'])
            id_pel = sel.split(" - ")[0]
            n = st.text_input("Nama Baru")
            k = st.text_input("Kontak Baru")
            if st.form_submit_button("Update"):
                idx = df.index[df['ID'] == id_pel][0]
                df.at[idx, 'Nama Pelanggan'] = n
                df.at[idx, 'Kontak'] = k
                db.save_pelanggan(df)
                st.rerun()
elif t == "Hapus":
    if not df.empty:
        with st.form("del"):
            sel = st.selectbox("Pilih", df['ID'] + " - " + df['Nama Pelanggan'])
            id_pel = sel.split(" - ")[0]
            if st.form_submit_button("Hapus"):
                df = df[df['ID'] != id_pel]
                db.save_pelanggan(df)
                st.rerun()
