s = "Belajar Python itu Menyenangkan"

# print(s[0])
# print(s[-1])
# print(s[7])

# print(s[8:14])
# print(s[18:])
# print(s[:7])

# kata = input("Masukkan kata: ")

# balik = kata[::-1]

# print("Kata terbalik:", balik)

# if kata == balik:
#     print("Kata tersebut adalah palindrom")
# else:
#     print("Kata tersebut bukan palindrom")

# kalimat = "BPrOaGikRtoAdMiItMuINtuGhpPyYcThHoOnN"

# kode = kalimat[7::1]

# print(kode)

nama_salah = "mUHAMMAD fAHRI"

spasi = nama_salah.index(" ")

kata1 = nama_salah[:spasi]
kata2 = nama_salah[spasi + 1:]

kata1 = kata1[0].upper() + kata1[1:].lower()
kata2 = kata2[0].upper() + kata2[1:].lower()

nama_benar = kata1 + " " + kata2

print(nama_benar)