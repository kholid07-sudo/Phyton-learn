#Kuis Interaktif.py (portofolio-1)
import random
# Soal adalah Tuple
DAFTAR_SOAL = {
    # Bank soal kuis
    "Python" :[
        ("Apa fungsi print() dalam Python ?", "menampilkan output"),
        ("Apa tipe data dari nilai True ?", "bool"),
        ("Apa fungsi input() ?", "menerima input"),
        ("Simbol apa yang digunakan untuk perkalian ?", "*"),
        ("	Apa fungsi len() ?", "menghitung panjang"),
    ],
    "Matematika" :[
        ("Berapa hasil dari 25 × 4 ?", "100"),
        ("Berapa hasil dari 144 ÷ 12 ?", "12"),
        ("Berapa akar kuadrat dari 169 ?", "13"),
        ("Berapa hasil dari 15² ?", "225"),
        ("Berapa hasil dari 75 + 125 ?", "200"),
    ],
    "Sains" :[
        ("Apa pusat energi sel ?", "mitokondria"),
        ("Planet apa yang paling dekat dengan Matahari ?", "merkurius"),
        ("Apa rumus kimia air ?", "h2o"),
        ("Organ apa yang berfungsi memompa darah ?", "jantung"),
        ("Apa nama proses tumbuhan membuat makanan ?", "fotosintesis"),
    ]
    }

def ajukan_soal(nomor, pertanyaan, jawaban_benar):
    '''Menampilkan satu soal, mengembalikan True jika benar'''
    jawaban = input(f"Soal {nomor}: {pertanyaan} ").strip().lower()
    if jawaban == jawaban_benar:
        print(f"✅ Benar!!\n")
        return True
    print(f"❌ Salah. Jawaban yang benar: {jawaban_benar}\n")
    return False

def hitung_nilai(skor, jumlah_soal):
    '''Mengubah skor menjadi nilai skala 1-100'''
    if jumlah_soal == 0:
        return 0
    return skor / jumlah_soal * 100

def simpan_hasil(nama, nilai):
    """Menambahkan  hasil kuis ke file hasil_kuis.txt."""
    with open("hasil_kuis.txt", "a") as berkas:
        berkas.write(f"{nama},{nilai:.0f}\n")
                
def tampilkan_papan_skor():
    """Membaca dan Menampilkan papan skor"""
    print(f"------ LEADERBOARD SAAT INI ------")
    try:
        with open("hasil_kuis.txt", 'r') as berkas:
            hasil_kuis = berkas.readlines()
            if not hasil_kuis:
                print("Belum ada data")
            else:
                daftar_skor = []
                for data in hasil_kuis:
                    nama, nilai = data.strip().split(",")
                    daftar_skor.append((nama, int(nilai)))
                    
                daftar_skor = sorted(
                    daftar_skor,
                    key=lambda data: data[1],
                    reverse=True
                )
                
                for nomor, (nama, nilai) in enumerate(daftar_skor, start=1):
                    print(f"{nomor}. {nama} - NILAI : {nilai}")
                    
    except FileNotFoundError:
        print(" File hasil_kuis belum tersedia!! ")
        
def pesan_skor_akhir(nilai):
    '''
    menampilkan pesan berdasarkan nilai kita setelah menjawab soal
    '''
    
    if nilai >= 80:
        print(f"Masya Allah, Luar biasa!!.\n Nilai Akhir kamu: {nilai:.0f}. ")
    elif nilai >= 60:
        print(f"Bagus!!, Terus semangat belajar ya!.\n Nilai Akhir kamu: {nilai:.0f}. ")
    else: 
        print(f"Ayo coba lagi ya, SEMANGAT!!.\n Nilai Akhir kamu: {nilai:.0f}. ")
        
        
def pesan_pengunjung(nama, saran):
    """
    Meminta saran dari pengguna dan menuliskan nama da sarannya di data_dan_saran.txt
    """
    try:
        with open("data_dan_saran.txt", "r") as file:
            daftar = file.readlines()
        
    except FileNotFoundError:
         daftar = []
        
    urut = len(daftar) + 1   
    
    if not saran.strip():
        saran = "tidak ada saran"
        
    with open("data_dan_saran.txt", "a") as file:
            file.write(f"{urut}. {nama}|{saran}\n")
        
def soal(nama):
    """ 
    Memberi pilihan soal tema yang ingin di pelajari lalu menampilkan soal yang dipilih
    """
    while True:
        print("===== SILAHKAN PILIH TEMA =====")
        print(f"1.Python\n2.Matematika\n3.Sains")
        tema = input("Masukkan tema yang ingin di pilih (1/2/3) : ")
         
        # dictionary digunakan agar tidak terjadi pengulangan penulisan kode yang 
        # berbeda jika menggunakan if/else
        pilihan_tema = {
            
            "1" : "Python",
            "2" : "Matematika",
            "3" : "Sains"
        }
        
        if tema not in pilihan_tema:
            print("Tema tidak tersedia")
            continue
        
        tema_terpilih = DAFTAR_SOAL[pilihan_tema[tema]].copy()
        # menggunakan copy() agar tak mengubah soal asli
        
        random.shuffle(tema_terpilih)
        
        skor = 0
        
        for nomor, (pertanyaan, jawban_benar) in enumerate(tema_terpilih, start=1):
            if ajukan_soal(nomor, pertanyaan, jawban_benar):
                skor += 1
        
        nilai = hitung_nilai(skor, len(tema_terpilih))
        
        print(f"{nama}, Selamat!! kamu benar {skor} dari {len(tema_terpilih)} soal.")
        
        pesan_skor_akhir(nilai)
        
        simpan_hasil(nama, nilai)
        
        break
                        
def main():
    print("=== KUIS INTERAKTIF ===")
    nama = input("Nama Kamu :  ").title() 
    while True:
        print("==== MENU PILIHAN ====")
        print(f" 1.Mulai Kuis\n 2.Leaderboard\n 3.Keluar")
        print("-"*20)
        try:
            menu = int(input(f"Silahkan masukkan (nomor) untuk memilih menu :   ").lower())
            
            if menu == 1 :
                soal(nama)
            elif menu == 2:
                tampilkan_papan_skor()
            elif menu == 3:  
                saran = input("Silahkan masukkan saran anda (enter bila tidak ada):  ")
                print(f"Terimakasih telah berkunjung :) ")
                pesan_pengunjung(nama, saran)
                break
            else:
                print(f"Menu belum tersedia")
                     
        except ValueError:
            print(f"Masukkan angka dari menu yang ingin di pilih (1/2/3)")
    
if __name__ == "__main__": 
    main()