

# file = open("puisi.txt", "r")

# for baris in file:
#     print(baris.upper(), end="")

# file.close()



# file = open("mbox-short.txt", "r")
# total = 0
# jumlah = 0

# for baris in file:
#     if baris.startswith("X-DSPAM-Confidence:"):
#         angka = float(baris[20:])
#         total += angka
#         jumlah += 1

# rata_rata = total / jumlah

# print("Average spam confidence:", rata_rata)

# file.close()



nama_file = input("Masukkan nama file: ")

if nama_file == "na na boo boo":
    print("NA NA BOO BOO TO YOU - You have been punk'd!")
else:
    try:
        file = open(nama_file)

        for baris in file:
            print(baris.upper(), end="")

        file.close()

    except FileNotFoundError:
        print("File tidak ditemukan!!!")