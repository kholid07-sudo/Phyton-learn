import re

data = "Pendapatan bulan ini adalah Rp 1,500,000, sedangkan pengeluaran sebesar Rp 850,000."

angka = re.findall(r"\d+", data)

print(angka)

import re

kalimat = "Hari ini, cuaca sangat cerah dan sejuk!"

kata = re.findall(r"\w+", kalimat)

print(kata)

import re

teks = "Kucing suka tidur. KUCING juga suka bermain. kucing adalah hewan peliharaan."

hasil = re.findall("kucing", teks)

print(hasil)
print("Jumlah:", len(hasil))

