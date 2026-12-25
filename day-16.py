# belanjaan = []

# belanjaan.append("Telur")
# belanjaan.append("Susu")
# belanjaan.append("Roti")

# belanjaan.insert(0, "Apel")
# belanjaan.remove("Susu")

# print(belanjaan)

# nilai = [98, 76, 88, 100, 54]

# nilai_urut = sorted(nilai)

# print("Nilai asli:", nilai)
# print("Nilai terurut:", nilai_urut)

# kalimat = input("Masukkan kalimat: ")

# kata = kalimat.split()

# print("Jumlah kata:", len(kata))

# kata.sort()

# print("Kata terurut:", kata)

# a = [1, 2, 3, 4, 5]
# b = a
# c = a.copy()

# b[1] = 20
# c[1] = 30

# print(f"a = {a}")
# print(f"b = {b}")
# print(f"c = {c}")

nilai_ujian = [45, 67, 88, 52, 91, 76, 60]

nilai_lulus = [nilai for nilai in nilai_ujian if nilai >= 65]

predikat = ["Lulus" if nilai >= 65 else "Remedial" for nilai in nilai_ujian]

print("Nilai lulus:", nilai_lulus)
print("Predikat:", predikat)