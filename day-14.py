# file = open("log_kegiatan.txt", "a") 

# kegiatan = input("Apa kegiatanmu hari ini? ")  

# file.write(kegiatan + "\n")  

# file.close() 

# print("Kegiatan berhasil disimpan!")

# sumber = open("sumber.txt", "r")  
# tujuan = open("salinan.txt", "w")  

# isi = sumber.read()  
# tujuan.write(isi)  

# sumber.close() 
# tujuan.close()  

# print("File berhasil disalin!")

import os  

nama_file = input("Masukkan nama file yang ingin dihapus: ")

if os.path.exists(nama_file):  
    konfirmasi = input(f"Yakin ingin menghapus {nama_file}? (y/n): ")

    if konfirmasi.lower() == "y":  
        os.remove(nama_file)  
        print("File berhasil dihapus!")
    else:
        print("Penghapusan dibatalkan.")
else:
    print("File tidak ditemukan.")
