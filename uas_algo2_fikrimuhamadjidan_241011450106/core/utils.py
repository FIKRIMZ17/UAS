import re
import os
import pandas as pd
from core.models import Mahasiswa

# ==============================================================================
# VALIDASI INPUT MENGGUNAKAN REGULAR EXPRESSION (REGEX)
# ==============================================================================

def validasi_nim(nim: str):
    """
    Validasi NIM: Harus tepat terdiri dari 10 digit angka saja.
    Jika salah, melempar ValueError (Exception Handling).
    """
    pola_nim = r"^\d{10}$"
    if not re.match(pola_nim, nim):
        raise ValueError("Format NIM tidak valid! Harus tepat terdiri dari 10 digit angka (contoh: 2301012345).")


def validasi_email(email: str):
    """
    Validasi Email: Memastikan format email standar (ada @ dan domain valid).
    Jika salah, melempar ValueError (Exception Handling).
    """
    pola_email = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.match(pola_email, email):
        raise ValueError("Format Email salah! Pastikan menggunakan struktur email yang benar (contoh: nama@univ.ac.id).")


def validasi_nama(nama: str):
    """Validasi Nama: Minimal harus 3 karakter agar tidak kosong."""
    if len(nama.strip()) < 3:
        raise ValueError("Nama lengkap terlalu pendek! Minimal harus terdiri dari 3 karakter.")


# ==============================================================================
# SISTEM FILE I/O & DATABASE MANAGER
# ==============================================================================

class DatabaseManager:
    def __init__(self, filename="mahasiswa.csv"):
        self.filename = filename
        self.mhs_list = []  # Array/List of Objects penampung data di memori
        self.muat_dari_file()

    def muat_dari_file(self):
        """Membaca data dari file CSV menggunakan Pandas (File I/O Input)"""
        if os.path.exists(self.filename):
            try:
                # Membaca NIM sebagai string agar angka nol di depan tidak hilang
                df = pd.read_csv(self.filename, dtype={'NIM': str})
                self.mhs_list = []
                for _, row in df.iterrows():
                    mhs = Mahasiswa(
                        nim=str(row['NIM']),
                        nama=row['Nama'],
                        email=row['Email'],
                        jurusan=row['Jurusan'],
                        gpa=float(row['GPA / IPK'])
                    )
                    self.mhs_list.append(mhs)
            except Exception as e:
                # Mengembalikan list kosong jika file korup/error saat dibaca
                self.mhs_list = []

    def simpan_ke_file(self):
        """Menyimpan data seluruh objek ke dalam file CSV (File I/O Output)"""
        try:
            data = [mhs.to_dict() for mhs in self.mhs_list]
            df = pd.DataFrame(data)
            df.to_csv(self.filename, index=False)
        except Exception as e:
            raise IOError(f"Gagal menulis data ke file penyimpanan: {e}")

    def tambah_mahasiswa(self, mhs: Mahasiswa):
        """Menambahkan objek mahasiswa baru ke dalam list dan langsung disimpan"""
        # Cek apakah NIM sudah terdaftar (Duplikasi Data)
        for item in self.mhs_list:
            if item.get_nim() == mhs.get_nim():
                raise ValueError(f"Mahasiswa dengan NIM {mhs.get_nim()} sudah terdaftar di dalam sistem!")
        
        self.mhs_list.append(mhs)
        self.simpan_ke_file()

    def ubah_mahasiswa(self, nim: str, nama_baru: str, email_baru: str, jurusan_baru: str, gpa_baru: float) -> bool:
        """Mencari objek mahasiswa berdasarkan NIM dan memperbarui datanya"""
        for mhs in self.mhs_list:
            if mhs.get_nim() == nim:
                mhs.nama = nama_baru
                mhs.email = email_baru
                mhs.jurusan = jurusan_baru
                mhs.gpa = gpa_baru
                self.simpan_ke_file()
                return True
        return False

    def hapus_mahasiswa(self, nim: str) -> bool:
        """Menghapus mahasiswa dari list berdasarkan NIM"""
        for i, mhs in enumerate(self.mhs_list):
            if mhs.get_nim() == nim:
                del self.mhs_list[i]
                self.simpan_ke_file()
                return True
        return False
