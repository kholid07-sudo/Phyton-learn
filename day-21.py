import re

nomor = input("Masukkan nomor telepon: ")

if re.search(r"^\d+$", nomor) and 10 <= len(nomor) <= 13:
    print("Format nomor telepon valid.")
else:
    print("Format tidak valid.")
    
import re

teks = "python adalah bahasa yang menyenangkan, python mudah dipelajari."

hasil_search = re.search('python', teks)
print(hasil_search.group())

hasil_findall = re.findall('python', teks)
print(hasil_findall)


import re

kalimat = "Kucing, anjing, dan burung adalah hewan peliharaan."

hasil = re.findall(r"\b\w*g\b", kalimat)

print(hasil)