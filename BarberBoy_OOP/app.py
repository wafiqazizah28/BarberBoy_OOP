import streamlit as st
from data_manager import BarberShopDB

db = BarberShopDB()

st.set_page_config(page_title="BarberBoy System", layout="centered", page_icon="💈")

if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

if not st.session_state['logged_in']:
    st.markdown('''
        <style>
            .stApp { background-color: #161625; }
            .login-card {
                background-color: #1e1e2f;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.3);
                text-align: center;
            }
            div.stButton > button {
                background-color: #ff6b6b !important;
                color: white !important;
                width: 100%;
                border: none;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
            }
            .stTextInput > div > div > input {
                background-color: #2c2c42 !important;
                color: white !important;
                border: 1px solid #444 !important;
            }
            .hint-box {
                background-color: #2a5298;
                color: white;
                padding: 10px;
                border-radius: 5px;
                font-size: 0.9em;
                margin-top: 20px;
            }
            [data-testid="stSidebar"] { display: none; }
            [data-testid="stHeader"] { display: none; }
        </style>
    ''', unsafe_allow_html=True)

    st.markdown('<div class="login-card">', unsafe_allow_html=True)
    st.markdown("<h1 style='color:white;'>💈 Barbershop Pro</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:white;'>Sistem Manajemen Admin Berbasis OOP</p>", unsafe_allow_html=True)
    
    with st.form("login_form"):
        st.markdown("<h3 style='color:white;'>Login Admin</h3>", unsafe_allow_html=True)
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login Masuk")
        
        if submit:
            if username == "admin" and password == "admin123":
                st.session_state['logged_in'] = True
                st.rerun()
            else:
                st.error("Username atau Password salah!")
                
    st.markdown('<div class="hint-box">💡 Hint: Username: admin | Password: admin123</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    st.stop()

dashboard = st.Page("pages/0_Dashboard.py", title="Dashboard", icon="💈")
layanan = st.Page("pages/1_Kelola_Layanan.py", title="Kelola Layanan")
pelanggan = st.Page("pages/2_Data_Pelanggan.py", title="Data Pelanggan")
reservasi = st.Page("pages/3_Booking_Reservasi.py", title="Booking Reservasi")
riwayat = st.Page("pages/4_Kasir_Riwayat.py", title="Kasir dan Laporan", icon="📜")

pg = st.navigation([dashboard, layanan, pelanggan, reservasi, riwayat])

st.sidebar.markdown("---")
if st.sidebar.button("Logout"):
    st.session_state['logged_in'] = False
    st.rerun()

pg.run()
