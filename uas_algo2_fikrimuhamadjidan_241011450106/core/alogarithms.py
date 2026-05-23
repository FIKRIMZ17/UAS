import time

# ==============================================================================
# ALGORITMA PENGURUTAN (SORTING)
# ==============================================================================

def bubble_sort(daftar_mahasiswa: list, berdasarkan: str) -> tuple:
    """
    Mengurutkan data mahasiswa dengan Bubble Sort.
    """
    arr = list(daftar_mahasiswa)
    n = len(arr)
    
    mulai_waktu = time.perf_counter()
    
    for i in range(n):
        for j in range(0, n - i - 1):
            val1 = arr[j].get_nim() if berdasarkan == "NIM" else arr[j].gpa
            val2 = arr[j+1].get_nim() if berdasarkan == "NIM" else arr[j+1].gpa
            
            if val1 > val2:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                
    waktu_eksekusi = time.perf_counter() - mulai_waktu
    return arr, waktu_eksekusi


def selection_sort(daftar_mahasiswa: list, berdasarkan: str) -> tuple:
    """
    Mengurutkan data mahasiswa dengan Selection Sort.
    """
    arr = list(daftar_mahasiswa)
    n = len(arr)
    
    mulai_waktu = time.perf_counter()
    
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            val1 = arr[j].get_nim() if berdasarkan == "NIM" else arr[j].gpa
            val2 = arr[min_idx].get_nim() if berdasarkan == "NIM" else arr[min_idx].gpa
            
            if val1 < val2:
                min_idx = j
                
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        
    waktu_eksekusi = time.perf_counter() - mulai_waktu
    return arr, waktu_eksekusi


# ==============================================================================
# ALGORITMA PENCARIAN (SEARCHING)
# ==============================================================================

def linear_search(daftar_mahasiswa: list, kata_kunci: str) -> tuple:
    """
    Mencari mahasiswa berdasarkan kecocokan NIM atau Nama (Sequential/Linear).
    """
    hasil = []
    mulai_waktu = time.perf_counter()
    
    for mhs in daftar_mahasiswa:
        if kata_kunci.lower() in mhs.get_nim().lower() or kata_kunci.lower() in mhs.nama.lower():
            hasil.append(mhs)
            
    waktu_eksekusi = time.perf_counter() - mulai_waktu
    return hasil, waktu_eksekusi


def binary_search(daftar_mahasiswa: list, nim_target: str) -> tuple:
    """
    Mencari mahasiswa secara spesifik menggunakan NIM dengan Binary Search.
    """
    mulai_waktu = time.perf_counter()
    
    # Memanggil bubble_sort internal untuk memastikan data terurut
    terurut, _ = bubble_sort(daftar_mahasiswa, berdasarkan="NIM")
    
    low = 0
    high = len(terurut) - 1
    hasil = []
    
    while low <= high:
        mid = (low + high) // 2
        nim_mid = terurut[mid].get_nim()
        
        if nim_mid == nim_target:
            hasil.append(terurut[mid])
            break
        elif nim_mid < nim_target:
            low = mid + 1
        else:
            high = mid - 1
            
    waktu_eksekusi = time.perf_counter() - mulai_waktu
    return hasil, waktu_eksekusi
