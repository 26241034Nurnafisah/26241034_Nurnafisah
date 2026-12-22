
# Tugas Pertemuan 9 Percabangan Lanjutan (elif)
# Nama : Nurnafisah
# NIM  : 26241034

nama = input("Masukkan nama lengkap: ")
nim = input("Masukkan NIM: ")
nilai = float(input("Masukkan nilai akhir: "))
kehadiran = float(input("Masukkan kehadiran (%): "))

# TUGAS 1: menentukan nilai huruf dengan if-elif-else
if nilai >= 85:
    huruf = "A"
elif nilai >= 70:
    huruf = "B"
elif nilai >= 55:
    huruf = "C"
else:
    huruf = "D"

# TUGAS 2: menentukan status kelulusan dengan if-else dan operator and
if nilai >= 70 and kehadiran >= 80:
    status = "Lulus"
else:
    status = "Tidak Lulus"

# TUGAS 3: menampilkan laporan hasil
print("========== HASIL AKADEMIK ==========")
print("Nama        :", nama)
print("NIM         :", nim)
print("Nilai Akhir :", nilai)
print("Kehadiran   :", str(kehadiran) + "%")
print("Nilai Huruf :", huruf)
print("Status      :", status)
print("====================================")