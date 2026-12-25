
# kondisi = 10
# while kondisi >= 0 :
#     print(kondisi)
#     kondisi -= 1

# angka_rahasia = 7
# while True:
#     tebak = int(input("Tebak Angka Rahasia : "))
#     if tebak == angka_rahasia :
#         print("selamat tebakan anda benar")
#         break
#     else:
#         print("salah silahkan tebak lagi")
        
# print("Terima kasih sudah bermain")

total = 0
count = 0

while True:
    angka = input("Masukkan angka: ")

    if angka == "done":
        break

    try:
        angka = float(angka)
    except:
        print("Input tidak valid!")
        continue

    total += angka
    count += 1

print("Total:", total)
print("Banyaknya angka:", count)

if count > 0:
    rata_rata = total / count
    print("Rata-rata:", rata_rata)
else:
    print("Rata-rata: 0")