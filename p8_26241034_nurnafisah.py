# Pertemuan 8 - Percabangan Dasar: if-else
# Nama : Nurnafisah
# NIM  : 26241034

nama = input("Masukkan nama: ")
nim = input("Masukkan NIM: ")

# Ambil dua digit terakhir NIM, lalu ubah ke bilangan bulat
dua_digit = nim[-2:]
angka = int(dua_digit)

# Keputusan 1: genap atau ganjil
if angka % 2 == 0:
    jenis = "Genap"
else:
    jenis = "Ganjil"

# Keputusan 2: kategori angka
if angka >= 50:
    kategori = "50 atau lebih"
else:
    kategori = "Kurang dari 50"

print()
print("========== ANALISIS NIM ==========")
print("Nama            :", nama.title())
print("NIM             :", nim)
print("Dua digit akhir :", dua_digit)
print("Jenis bilangan  :", jenis)
print("Kategori angka  :", kategori)
print("==================================")
