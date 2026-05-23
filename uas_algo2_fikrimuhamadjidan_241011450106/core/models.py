import os
import pandas as pd

class Manusia:
    """Base Class untuk mendemonstrasikan Pewarisan (Inheritance)"""
    def __init__(self, nama: str, email: str):
        self.nama = nama
        self.email = email

    def tampilkan_profil(self) -> str:
        """Metode Virtual untuk Polimorfisme"""
        return f"Nama: {self.nama} | Email: {self.email}"


class Mahasiswa(Manusia):
    """Derived Class dengan Enkapsulasi Atribut Private"""
    def __init__(self, nim: str, nama: str, email: str, jurusan: str, gpa: float):
        super().__init__(nama, email)
        # Enkapsulasi: __nim bersifat private agar aman
        self.__nim = nim 
        self.jurusan = jurusan
        self.gpa = gpa

    # Getter untuk mengakses NIM dari luar class
    def get_nim(self) -> str:
        return self.__nim

    # Setter untuk mengubah data NIM
    def set_nim(self, nim_baru: str):
        self.__nim = nim_baru

    # Polimorfisme: Meng-override metode dari induk class Manusia
    def tampilkan_profil(self) -> str:
        return f"[Mahasiswa] NIM: {self.__nim} - {self.nama} ({self.jurusan})"

    # Mengubah data object menjadi bentuk Dictionary agar bisa dibaca tabel Pandas
    def to_dict(self) -> dict:
        return {
            "NIM": self.__nim,
            "Nama": self.nama,
            "Email": self.email,
            "Jurusan": self.jurusan,
            "GPA / IPK": self.gpa
        }
