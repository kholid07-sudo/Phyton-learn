# def buat_email(nama_pengguna, domain="coding.com"):
#     nama_email = nama_pengguna.lower() + domain
#     return nama_email

# print(f"My e-mail : {buat_email("Budi")}")
# print(f"My e-mail : {buat_email("Budi","belajar.com")}")

# def kirim_paket(barang, tujuan, berat_kg, asuransi=False, express=False):
#     print(f"Paket: {barang} | Tujuan: {tujuan} | Berat: {berat_kg} kg")
#     print(f"Asuransi: {asuransi} | Express: {express}")
    
# print(kirim_paket(barang="Buku Tulis", berat_kg=20, tujuan="Jawa Timur"))
# print(kirim_paket(barang="Buku", berat_kg=2, tujuan="Bandung", express=True))d

# def analisis_angka (a,b,c) :
#     jumlah = a + b + c
#     rata = jumlah / 3
#     terbesar = max(a, b, c)
#     return jumlah, rata, terbesar

# total, rata_rata, biggest = analisis_angka(10,20,15)
# print(f"Total angka : {total}")
# print(f"Rata-rata angka : {rata_rata}")
# print(f"Angka terbesar : {biggest}")

# def kalkulasi_persegi_panjang(panjang, lebar):
#     """ 
#     Kalkulasi persegi panjang
    
#     fungsi ini menerima panjang dan lebar suatu persegi panjang lalu di hitung luas dan keliling persegi panjang itu dan dikembalikan dalam bentuk tuple
#     tuple adalah tipe data dalam Python yang dipakai untuk menyimpan banyak nilai dalam satu variabel
    
#     args :
#         panjang_cm (float)
#         lebar_cm (float)
        
#     returns:
#          tuple = luas dan keliling persegi panjang
#     """
#     luas = panjang * lebar
#     keliling = 2 * (panjang + lebar)
#     return luas, keliling

# print(kalkulasi_persegi_panjang.__doc__)

def get_luas_lingkaran(radius):
    return 3.14159 * (radius ** 2)

get_luas_lingkaran_lambda = lambda radius : 3.14159 * (radius ** 2)

hasil1 = get_luas_lingkaran(10)
hasil2 = get_luas_lingkaran_lambda(10)
print(hasil1)
print(hasil2)