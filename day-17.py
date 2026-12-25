biodata = {
    "nama": "Kholid",
    "umur": 17,
    "hobi": ["Coding", "Membaca", "Belajar Teknologi"],
    "sudah_menikah": False
}

print(biodata)

print(biodata["nama"])

print(biodata["hobi"][0])


biodata["kota"] = "Bekasi"

biodata["umur"] = biodata["umur"] + 1

print(biodata)


# print(biodata["pekerjaan"])

print(biodata.get("pekerjaan"))

print(biodata.get("pekerjaan", "Pelajar"))

kalimat = input("Masukkan kalimat: ").lower()

kata_kata = kalimat.split()
penghitung_kata = {}

for kata in kata_kata:
    penghitung_kata[kata] = penghitung_kata.get(kata, 0) + 1

print(penghitung_kata)