# harga_buah = {
#     "apel": 5000,
#     "jeruk": 8500,
#     "mangga": 7800,
#     "pisang": 3000
# }

# total = 0

# for buah, harga in harga_buah.items():
#     print(f"Harga 1 kg {buah} adalah Rp {harga}")
#     total += harga

# print("Total harga semua buah: Rp", total)

# kontak = {}


# kontak["Ibu"] = "081234567890"
# kontak["Ayah"] = "082345678901"
# kontak["Teman"] = "083456789012"


# kontak["Ibu"] = "089876543210"


# kontak.pop("Teman")

# print(kontak)

# produk = {
#     "PROD001": {
#         "nama": "Laptop",
#         "harga": 7500000,
#         "stok": 10
#     },

#     "PROD002": {
#         "nama": "Keyboard",
#         "harga": 250000,
#         "stok": 20
#     }
# }

# print("Nama:", produk["PROD002"]["nama"])
# print("Harga:", produk["PROD002"]["harga"])

# nama_file = input("Masukkan nama file: ")

# file = open(nama_file)

# penghitung_hari = {}

# for baris in file:
#     if baris.startswith("From "):
#         kata = baris.split()
#         hari = kata[2]

#         penghitung_hari[hari] = penghitung_hari.get(hari, 0) + 1

# file.close()

# print(penghitung_hari)