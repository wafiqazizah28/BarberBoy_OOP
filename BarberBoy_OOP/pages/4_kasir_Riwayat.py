import streamlit as st
import pandas as pd
import uuid
from datetime import datetime
from data_manager import BarberShopDB

db = BarberShopDB()
st.title("Kasir dan Laporan")

tab1, tab2 = st.tabs(["Kasir", "Laporan"])

with tab1:
    res = db.get_reservasi()
    trans = db.get_transaksi()
    res_sel = res[res['Status'] == 'Selesai']
    res_pending = res_sel[~res_sel['Kode'].isin(trans['Kode Reservasi'])]
    
    if not res_pending.empty:
        pilih = st.selectbox("Pilih Reservasi", res_pending['Kode'] + " - " + res_pending['Nama Pelanggan'])
        kode = pilih.split(" - ")[0]
        data = res_pending[res_pending['Kode'] == kode].iloc[0]
        lay = db.get_layanan()
        harga = lay[lay['Nama Layanan'] == data['Layanan']]['Harga'].values
        val_harga = int(harga[0]) if len(harga) > 0 else 0
        
        st.write(f"Layanan: **{data['Layanan']}**")
        st.write(f"Total Biaya: **Rp {val_harga:,}**")
        
        bayar = st.number_input("Nominal", step=1000)
        if st.button("Proses"):
            if bayar >= val_harga:
                kembalian = bayar - val_harga
                n_trans = pd.DataFrame([{'ID Transaksi': "TRX-"+str(uuid.uuid4())[:6].upper(), 'Tanggal': datetime.now().strftime("%Y-%m-%d %H:%M"), 'Kode Reservasi': kode, 'Total': val_harga, 'Bayar': bayar, 'Kembalian': kembalian}])
                db.save_transaksi(pd.concat([trans, n_trans]))
                st.success(f"Sukses! Kembalian Rp {kembalian:,}")
                st.balloons()
            else:
                st.error("Uang kurang!")
    else:
        st.info("Tidak ada pembayaran tertunda.")

with tab2:
    st.dataframe(db.get_transaksi(), use_container_width=True)
