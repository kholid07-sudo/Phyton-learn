# kalkulator
try:
    angka1 = float(input("Angka pertama: "))
    angka2 = float(input("Angka kedua: "))
    operasi = input("Operasi (+, -, *, /): ")

    if operasi == "+":
        print("Hasil:", angka1 + angka2)
    elif operasi == "-":
        print("Hasil:", angka1 - angka2)
    elif operasi == "*":
        print("Hasil:", angka1 * angka2)
    elif operasi == "/":
        print("Hasil:", angka1 / angka2)
    else:
        print("Operasi tidak tersedia.")

except ValueError:
    print("Input harus berupa angka.")

except ZeroDivisionError:
    print("Tidak bisa dibagi dengan nol.")

# 2
try:
    angka1 = float(input("Angka pertama: "))
    angka2 = float(input("Angka kedua: "))
    angka3 = float(input("Angka ketiga: "))

    rata_rata = (angka1 + angka2 + angka3) / 3

except ValueError:
    print("Input harus berupa angka.")

else:
    print("Rata-rata:", rata_rata)


# 3
try:
    celsius = float(input("Masukkan suhu Celsius: "))
    fahrenheit = (celsius * 9 / 5) + 32

except ValueError:
    print("Input harus berupa angka.")

else:
    print("Suhu Fahrenheit:", fahrenheit)

finally:
    print("=== Konversi selesai ===")

# 4
nama = input("Nama produk: ")

if not nama:
    print("Nama produk tidak boleh kosong.")
else:
    try:
        harga = float(input("Harga: "))

        if harga <= 0:
            print("Harga harus lebih dari 0.")
        else:
            stok = int(input("Stok: "))

            if stok < 0:
                print("Stok tidak boleh negatif.")
            else:
                print("\n=== Data Produk ===")
                print(f"Nama: {nama}")
                print(f"Harga: Rp{harga:.2f}")
                print(f"Stok: {stok}")

    except ValueError as e:
        print(f"Error: {e}")

# 5
try:
    harga = float(input("Harga asli: "))
    diskon = float(input("Diskon (%): "))

    if harga <= 0:
        print("Harga harus lebih dari 0.")
    elif diskon < 0 or diskon > 100:
        print("Diskon harus 0 sampai 100.")
    else:
        jumlah_diskon = harga * diskon / 100
        harga_akhir = harga - jumlah_diskon

        print(f"Harga asli: Rp{harga:.2f}")
        print(f"Jumlah diskon: Rp{jumlah_diskon:.2f}")
        print(f"Harga setelah diskon: Rp{harga_akhir:.2f}")

except ValueError:
    print("Input harus berupa angka.")

finally:
    print("=== Kalkulasi selesai ===")