
# for i in range(0, 71, 7):
#     print(i)

# kalimat = "phyton"
# kalimat_terbalik = ""
# for huruf in kalimat:
#     kalimat_terbalik = huruf + kalimat_terbalik
#     if kalimat_terbalik == "notyhp" :
#      print(kalimat_terbalik)
#     else :
#         continue

# count = 0
# for i in range(1, 51):
#     if i % 3 == 0 and i % 5 == 0 :
#         count += 1
        
#         print(f"jumlah {count} = {i}")

# for i in range(5, 0, -1):
#     for j in range(i):
#         print("*", end="")
#     print()

angka = int(input("Masukkan angka: "))

hasil_faktorial = 1

for i in range(1, angka + 1):
    hasil_faktorial *= i

print("Faktorial:", hasil_faktorial)