import streamlit as st
import pandas as pd
import uuid
from data_manager import BarberShopDB

db = BarberShopDB()
st.title("Kelola Layanan")

df = db.get_layanan()
st.dataframe(df, use_container_width=True)

t = st.radio("Tindakan", ["Tambah", "Edit", "Hapus"], horizontal=True)
if t == "Tambah":
    with st.form("add"):
        n = st.text_input("Nama")
        h = st.number_input("Harga", min_value=0)
        if st.form_submit_button("Simpan"):
            id_lay = "LYN-" + str(uuid.uuid4())[:4].upper()
            df = pd.concat([df, pd.DataFrame([{'ID': id_lay, 'Nama Layanan': n, 'Harga': h}])])
            db.save_layanan(df)
            st.rerun()
elif t == "Edit":
    if not df.empty:
        with st.form("edit"):
            id_lay = st.selectbox("Pilih", df['ID'])
            n = st.text_input("Nama Baru")
            h = st.number_input("Harga Baru", min_value=0)
            if st.form_submit_button("Update"):
                idx = df.index[df['ID'] == id_lay][0]
                df.at[idx, 'Nama Layanan'] = n
                df.at[idx, 'Harga'] = h
                db.save_layanan(df)
                st.rerun()
elif t == "Hapus":
    if not df.empty:
        with st.form("del"):
            id_lay = st.selectbox("Pilih", df['ID'])
            if st.form_submit_button("Hapus"):
                df = df[df['ID'] != id_lay]
                db.save_layanan(df)
                st.rerun()
