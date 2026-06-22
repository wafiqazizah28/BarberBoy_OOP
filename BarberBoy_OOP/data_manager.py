import pandas as pd
import os

class BarberShopDB:
    def __init__(self, data_dir='data'):
        self.data_dir = data_dir
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
            
        self.f_layanan = os.path.join(self.data_dir, 'layanan.csv')
        self.f_reservasi = os.path.join(self.data_dir, 'reservasi.csv')
        self.f_pelanggan = os.path.join(self.data_dir, 'pelanggan.csv')
        self.f_transaksi = os.path.join(self.data_dir, 'transaksi.csv')
        
        self._init_files()

    def _init_files(self):
        if not os.path.exists(self.f_layanan): pd.DataFrame(columns=['ID', 'Nama Layanan', 'Harga']).to_csv(self.f_layanan, index=False)
        if not os.path.exists(self.f_reservasi): pd.DataFrame(columns=['Kode', 'Nama Pelanggan', 'Jam', 'Layanan', 'Status']).to_csv(self.f_reservasi, index=False)
        if not os.path.exists(self.f_pelanggan): pd.DataFrame(columns=['ID', 'Nama Pelanggan', 'Kontak']).to_csv(self.f_pelanggan, index=False)
        if not os.path.exists(self.f_transaksi): pd.DataFrame(columns=['ID Transaksi', 'Tanggal', 'Kode Reservasi', 'Total', 'Bayar', 'Kembalian']).to_csv(self.f_transaksi, index=False)

    def load(self, file_path):
        return pd.read_csv(file_path)

    def save(self, df, file_path):
        df.to_csv(file_path, index=False)
        
    def get_layanan(self): return self.load(self.f_layanan)
    def get_reservasi(self): return self.load(self.f_reservasi)
    def get_pelanggan(self): return self.load(self.f_pelanggan)
    def get_transaksi(self): return self.load(self.f_transaksi)
    
    def save_layanan(self, df): self.save(df, self.f_layanan)
    def save_reservasi(self, df): self.save(df, self.f_reservasi)
    def save_pelanggan(self, df): self.save(df, self.f_pelanggan)
    def save_transaksi(self, df): self.save(df, self.f_transaksi)
