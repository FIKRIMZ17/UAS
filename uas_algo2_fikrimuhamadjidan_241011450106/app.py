import streamlit as st
import pandas as pd
import re
import os
import time

# ==============================================================================
# 1. STRUKTUR DATA UTAMA (OOP) & VALIDASI (REGEX)
# ==============================================================================
class Manusia:
    def __init__(self, nama: str, email: str):
        self.nama = nama
        self.email = email
    def tampilkan_profil(self) -> str:
        return f"Nama: {self.nama} | Email: {self.email}"

class Mahasiswa(Manusia):
    def __init__(self, nim: str, nama: str, email: str, jurusan: str, gpa: float):
        super().__init__(nama, email)
        self.__nim = nim 
        self.jurusan = jurusan
        self.gpa = gpa
    def get_nim(self) -> str:
        return self.__nim
    def tampilkan_profil(self) -> str:
        return f"[Polimorfisme Mahasiswa] NIM: {self.__nim} - {self.nama} ({self.jurusan})"
    def to_dict(self) -> dict:
        return {"NIM": self.__nim, "Nama": self.nama, "Email": self.email, "Jurusan": self.jurusan, "GPA / IPK": self.gpa}

def validasi_input(nim: str, nama: str, email: str):
    if not re.match(r"^\d{10}\$", nim):
        raise ValueError("NIM harus tepat berisi 10 digit angka saja.")
    if len(nama.strip()) < 3:
        raise ValueError("Nama lengkap minimal harus terdiri dari 3 karakter.")
    if not re.match(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\$", email):
        raise ValueError("Format email salah (contoh: nama@univ.ac.id).")

# ==============================================================================
# 2. ALGORITMA CORE (SORTING & SEARCHING)
# ==============================================================================
def bubble_sort(daftar: list, key: str) -> tuple:
    arr = list(daftar)
    n = len(arr)
    mulai = time.perf_counter()
    for i in range(n):
        for j in range(0, n - i - 1):
            v1 = arr[j].get_nim() if key == "NIM" else arr[j].gpa
            v2 = arr[j+1].get_nim() if key == "NIM" else arr[j+1].gpa
            if v1 > v2:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr, time.perf_counter() - mulai

def selection_sort(daftar: list, key: str) -> tuple:
    arr = list(daftar)
    n = len(arr)
    mulai = time.perf_counter()
    for i in range(n):
        m_idx = i
        for j in range(i + 1, n):
            v1 = arr[j].get_nim() if key == "NIM" else arr[j].gpa
            v2 = arr[m_idx].get_nim() if key == "NIM" else arr[m_idx].gpa
            if v1 < v2: m_idx = j
        arr[i], arr[m_idx] = arr[m_idx], arr[i]
    return arr, time.perf_counter() - mulai

def linear_search(daftar: list, kw: str) -> tuple:
    mulai = time.perf_counter()
    res = [m for m in daftar if kw.lower() in m.get_nim().lower() or kw.lower() in m.nama.lower()]
    return res, time.perf_counter() - mulai

def binary_search(daftar: list, target: str) -> tuple:
    mulai = time.perf_counter()
    sorted_arr, _ = bubble_sort(daftar, "NIM")
    low, high, res = 0, len(sorted_arr) - 1, []
    while low <= high:
        mid = (low + high) // 2
        if sorted_arr[mid].get_nim() == target:
            res.append(sorted_arr[mid])
            break
        elif sorted_arr[mid].get_nim() < target: low = mid + 1
        else: high = mid - 1
    return res, time.perf_counter() - mulai

# ==============================================================================
# 3. DATABASE MANAGER (FILE I/O)
# ==============================================================================
class DatabaseManager:
    def __init__(self, filename="mahasiswa.csv"):
        self.filename = filename
        self.mhs_list = []
        self.muat_data()

    def muat_data(self):
        if os.path.exists(self.filename):
            try:
                df = pd.read_csv(self.filename, dtype={'NIM': str})
                self.mhs_list = [Mahasiswa(str(r['NIM']), r['Nama'], r['Email'], r['Jurusan'], float(r['GPA / IPK'])) for _, r in df.iterrows()]
            except Exception:
                self.mhs_list = []

    def simpan_data(self):
        df = pd.DataFrame([m.to_dict() for m in self.mhs_list])
        df.to_csv(self.filename, index=False)

    def tambah(self, mhs: Mahasiswa):
        if any(x.get_nim() == mhs.get_nim() for x in self.mhs_list):
            raise ValueError(f"NIM {mhs.get_nim()} sudah terdaftar!")
        self.mhs_list.append(mhs)
        self.simpan_data()

    def ubah(self, nim: str, nama: str, email: str, jurusan: str, gpa: float):
        for m in self.mhs_list:
            if m.get_nim() == nim:
                m.nama, m.email, m.jurusan, m.gpa = nama, email, jurusan, gpa
                self.simpan_data()
                return True
        return False

    def hapus(self, nim: str):
        self.mhs_list = [m for m in self.mhs_list if m.get_nim() != nim]
        self.simpan_data()

# ==============================================================================
# 4. MANAJEMEN AKUN PENGGUNA (LOGIN & REGISTER SYSTEM)
# ==============================================================================
class AuthManager:
    def __init__(self, filename="users.csv"):
        self.filename = filename
        self.muat_users()

    def muat_users(self):
        if os.path.exists(self.filename):
            self.users_df = pd.read_csv(self.filename, dtype={'username': str, 'password': str})
        else:
            self.users_df = pd.DataFrame(columns=["username", "password"])
            self.users_df.to_csv(self.filename, index=False)

    def register(self, username, password):
        self.muat_users()
        u_clean = str(username).strip()
        p_clean = str(password).strip()
        
        if u_clean in self.users_df["username"].astype(str).values:
            return False, "Username sudah digunakan!"
        if len(u_clean) < 3 or len(p_clean) < 4:
            return False, "Username min. 3 karakter & Password min. 4 karakter!"
        
        new_user = pd.DataFrame([[u_clean, p_clean]], columns=["username", "password"])
        self.users_df = pd.concat([self.users_df, new_user], ignore_index=True)
        self.users_df.to_csv(self.filename, index=False)
        return True, "Registrasi berhasil! Silakan masuk."

    def login(self, username, password):
        self.muat_users()
        u_clean = str(username).strip()
        p_clean = str(password).strip()
        
        user_match = self.users_df[
            (self.users_df["username"].astype(str) == u_clean) & 
            (self.users_df["password"].astype(str) == p_clean)
        ]
        if not user_match.empty:
            return True
        return False

# ==============================================================================
# 5. ANTARMUKA HALAMAN (UI RENDERER)
# ==============================================================================
def render_dashboard(db):
    st.markdown('### 📊 Tampilan Dashboard Utama')
    if not db.mhs_list:
        st.warning("Database kosong. Silakan isi data di menu Kelola Data terlebih dahulu.")
        return
    c1, c2, c3 = st.columns(3)
    sort_by = c1.selectbox("Urutkan Kolom:", ["NIM", "GPA / IPK"])
    algo = c2.selectbox("Algoritma:", ["Bubble Sort", "Selection Sort"])
    if c3.button("🚀 Jalankan Sorting", use_container_width=True):
        data, t = bubble_sort(db.mhs_list, sort_by) if algo == "Bubble Sort" else selection_sort(db.mhs_list, sort_by)
        st.dataframe(pd.DataFrame([m.to_dict() for m in data]), use_container_width=True, hide_index=True)
        st.metric("Waktu Eksekusi Aktual", f"{t:.6f} detik")
    else:
        st.dataframe(pd.DataFrame([m.to_dict() for m in db.mhs_list]), use_container_width=True, hide_index=True)

def render_crud(db):
    st.markdown('### ➕ Manajemen Dimensi Data (CRUD)')
    t1, t2, t3 = st.tabs(["✨ Tambah Data", "✏️ Ubah Data", "🗑️ Hapus Data"])
    
    with t1:
        with st.form("f_add"):
            nim = st.text_input("NIM (10 Digit):")
            nama = st.text_input("Nama Lengkap:")
            email = st.text_input("Email Resmi:")
            jrs = st.selectbox("Jurusan:", ["Informatika", "Sistem Informasi", "Sains Data"])
            ipk = st.number_input("IPK:", 0.0, 4.0, step=0.01)
            if st.form_submit_button("Simpan Data", use_container_width=True):
                try:
                    validasi_input(nim, nama, email)
                    db.tambah(Mahasiswa(nim, nama, email, jrs, ipk))
                    st.success("Data berhasil ditambahkan!")
                    time.sleep(0.5)
                    st.rerun()
                except Exception as e:
                    st.error(f"Error: {e}")
                
    with t2:
        if not db.mhs_list:
            st.info("Tidak ada data.")
        else:
            sel_nim = st.selectbox("Pilih NIM:", [m.get_nim() for m in db.mhs_list], key="edit_sel")
            m_old = next(m for m in db.mhs_list if m.get_nim() == sel_nim)
            with st.form("f_edit"):
                e_nama = st.text_input("Nama:", value=m_old.nama)
                e_email = st.text_input("Email:", value=m_old.email)
                e_jrs = st.selectbox("Jurusan:", ["Informatika", "Sistem Informasi", "Sains Data"], index=["Informatika", "Sistem Informasi", "Sains Data"].index(m_old.jurusan))
                e_ipk = st.number_input("IPK:", 0.0, 4.0, value=m_old.gpa, step=0.01)
                if st.form_submit_button("Perbarui Data", use_container_width=True):
                    try:
                        validasi_input(sel_nim, e_nama, e_email)
                        db.ubah(sel_nim, e_nama, e_email, e_jrs, e_ipk)
                        st.success("Data diperbarui!")
                        time.sleep(0.5)
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error: {e}")
                    
    with t3:
        if not db.mhs_list:
            st.info("Tidak ada data.")
        else:
            h_nim = st.selectbox("Pilih NIM yang akan Dihapus:", [m.get_nim() for m in db.mhs_list], key="del_sel")
            if st.button("🔥 Konfirmasi Hapus", use_container_width=True, type="primary"):
                db.hapus(h_nim)
                st.success("Data berhasil dihapus dari sistem!")
                time.sleep(0.5)
                st.rerun()

def render_search(db):
    st.markdown('### 🔍 Modul Pencarian Data')
    m_search = st.radio("Metode Pencarian:", ["Linear Search", "Binary Search (Spesifik NIM)"], horizontal=True)
    kw = st.text_input("Masukkan Kata Kunci / NIM:")
    if kw:
        res, t = linear_search(db.mhs_list, kw) if m_search == "Linear Search" else binary_search(db.mhs_list, kw.strip())
        if res:
            st.success(f"Sistem menemukan {len(res)} data mahasiswa yang cocok.")
            st.dataframe(pd.DataFrame([m.to_dict() for m in res]), use_container_width=True, hide_index=True)
            st.metric("Waktu Pencarian", f"{t:.6f} detik")
            st.markdown("Output Polimorfisme:")
            for m in res:
                st.code(m.tampilkan_profil())
        else:
            st.error("Data tidak ditemukan.")

# ==============================================================================
# 6. KONTROLLER UTAMA PROGRAM & LOGIK FLOW
# ==============================================================================
st.markdown("""
    <style>
    .login-box { background-color: #F8FAFC; padding: 30px; border-radius: 15px; border: 1px solid #E2E8F0; margin-top: 20px; }
    .auth-title { text-align: center; color: #1E3A8A; font-weight: 700; margin-bottom: 20px; }
    </style>
""", unsafe_allow_html=True)

if 'db' not in st.session_state: 
    st.session_state.db = DatabaseManager()
if 'auth' not in st.session_state: 
    st.session_state.auth = AuthManager()
if 'is_logged_in' not in st.session_state: 
    st.session_state.is_logged_in = False
if 'user_aktif' not in st.session_state: 
    st.session_state.user_aktif = ""

db_instance = st.session_state.db
auth = st.session_state.auth

# --- GERBANG UTAMA: IF BELUM LOGIN ---
if not st.session_state.is_logged_in:
    c_left, c_mid, c_right = st.columns(3)
    with c_mid:
        st.markdown('<div class="login-box">', unsafe_allow_html=True)
        st.markdown('<h2 class="auth-title">🎓 Portal SEMOK</h2>', unsafe_allow_html=True)
        st.markdown('<p style="text-align:center; color:#64748B; margin-bottom:20px;">Sarana Edukasi Modern Orientasi Kampus</p>', unsafe_allow_html=True)
        tab_login, tab_reg = st.tabs(["🔒 Masuk (Login)", "📝 Daftar Akun (Register)"])
        
        with tab_login:
            with st.form("form_login"):
                log_user = st.text_input("Username:")
                log_pass = st.text_input("Password:", type="password")
                btn_login = st.form_submit_button("Masuk ke Sistem", use_container_width=True)
                if btn_login:
                    if auth.login(log_user, log_pass):
                        st.session_state.is_logged_in = True
                        st.session_state.user_aktif = log_user
                        st.success(f"Selamat datang {log_user}!")
                        time.sleep(0.5)
                        st.rerun()
                    else:
                        st.error("Username atau Password salah!")
                        
        with tab_reg:
            with st.form("form_register"):
                reg_user = st.text_input("Buat Username:")
                reg_pass = st.text_input("Buat Password:", type="password")
                btn_reg = st.form_submit_button("Daftarkan Akun Baru", use_container_width=True)
                if btn_reg:
                    sukses, pesan = auth.register(reg_user, reg_pass)
                    if sukses:
                        st.success(pesan)
                    else:
                        st.error(pesan)
        st.markdown('</div>', unsafe_allow_html=True)

# --- JIKA SUDAH LOGIN: TAMPILKAN SISTEM UTAMA ---
else:
    with st.sidebar:
        st.markdown(f"### 👤 Logged in as: {st.session_state.user_aktif}")
        st.markdown("## 🎓 Portal SEMOK")
        pilihan_menu = st.radio("Navigasi:", ["📊 Dashboard & Pengurutan", "➕ Kelola Data (CRUD)", "🔍 Pencarian Data"])
        st.markdown("---")
        if st.button("🚪 Keluar / Logout", use_container_width=True, type="secondary"):
            st.session_state.is_logged_in = False
            st.session_state.user_aktif = ""
            st.rerun()
        st.markdown("---")
        st.info(f"Fikri Muhamad Jidan\n\nNIM: 241011450106\n\nUAS Algoritma Pemrograman II")

    if pilihan_menu == "📊 Dashboard & Pengurutan":
        render_dashboard(db_instance)
    elif pilihan_menu == "➕ Kelola Data (CRUD)":
        render_crud(db_instance)
    elif pilihan_menu == "🔍 Pencarian Data":
        render_search(db_instance)
