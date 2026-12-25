def halo() :
    print("======== \n haloo!! \n========")    
halo()
    
def info_cuaca(kota, cuaca):
    print(f"di {kota}, cuaca hari ini {cuaca}")
info_cuaca( "jakarta", "berawan")

def kubik(angka):
    pangkat = angka ** 3
    return (pangkat)

hasil_kubik = kubik(4)
print(hasil_kubik)

def hitung_harga_akhir(harga_barang, persen_pajak):
    jumlah_pajak = harga_barang*(persen_pajak/100)
    harga_akhir = harga_barang + jumlah_pajak
    return (harga_akhir)

harga = float(input("masukkan harga barang : "))
pajak = float(input("masukkan besar pajak : "))

hasil = hitung_harga_akhir(harga, pajak)

print(f"harga akhir yang harus dibayar : {hasil}")

def fahrenheit_ke_celsius(temp_f):
    return (temp_f - 32) * 5 / 9


hasil = fahrenheit_ke_celsius(98.6)

print(hasil)