# print(True and False)
# print(True or False)
# print(not True)
# print((5 > 3) and (10 < 20))
# print((5 > 3) and (10 > 20))

# print(f"Total detik dalam satu hari: {24 * 60 * 60}")

#nama
nama = input("Masukkan nama :")

#  nilai ujian 
nilai = float(input("Masukkan nilai ujian: "))

#  rata-rata 
rata2 = float(input("Masukkan rata-rata kelas: "))

# Menghitung selisih 
selisih = nilai - rata2

# Menampilkan laporan nilai
print("=== Laporan Nilai ===")
print(f"Nama    : {nama}")
print(f"Nilai   : {nilai:.2f}")
print(f"Rata2   : {rata2:.2f}")
print(f"Selisih : {selisih:.2f}")