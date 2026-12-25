# kasir_kantin.py
# Program: Smart Kasir Kantin Sekolah (Fase 1)
# Materi : Pertemuan 1-8

def input_angka_positif(pesan_input):
    """ 
    Mengambil input angka dari user dan menangani error jika salah ketik (try-except).
    Hanya menerima angka lebih dari 0
    """
    try:
        nilai = float(input(pesan_input))
        if nilai <= 0:
            print("❌ Nilai harus lebih besar dari 0!\n")
            return None
        return nilai
    except ValueError:
        print("❌ Masukkan harus berupa angka yang valid!\n")
        return None
    
    
def hitung_diskon(subtotal_total, status_member):
        """ 
        Menghitung diskon member berdasarkan subtotal belanja
        -Santri/Member Belanja >= 50.000 -> diskon 10%
        -Santri/Member Belanja >= 25.000 -> diskon 5%
        -Non-member/Belanja di bawah 25.000 -> Tidak ada diskon
        """
        if status_member.lower() == 'ya':
            if subtotal_total >= 50000:
                return subtotal_total * 0.10
            elif subtotal_total >= 25000:
                return subtotal_total * 0.05
            else:
                return 0.0
        else:
            return 0.0
       
       
def hitung_voucher(kode_voucher):
    ''' 
    Voucher Diskon HEMAT5K
    '''
    
    if kode_voucher.upper() == "HEMAT5K":
        return 5000
    elif kode_voucher.lower() == "99bigsale":
        return 9000
    else:
        return 0
        # if kode_voucher.lower() == "ya":
        #     voucher = input("maskukkan kode voucher : ")
        #     if voucher == "HEMAT5K":
        #         return subtotal - 5000
        # else: 
        #     return 0.0
        
# def barang_2(chat):
#     """ 
#     Memasukkan barang 2 jika ada,
#     meminta barang selanjutnya dari costumer
#     """
#     barang = input(chat)
       
def infaq_masjid(pesan):
    ''' 
    Mengambil input infaq masjid
    '''
    infaq = input(pesan)
    if infaq.lower() == "ya":
        jumlah_infaq = input_angka_positif("Masukkan jumlah infaq : ")
        return jumlah_infaq
    elif infaq.lower() == "tidak":
        return 0
           
def cetak_struk(nama_barang_1, qty_1, harga_1,nama_barang_2, qty_2, harga_2, total_subtotal, subtotal_1, subtotal_2, diskon, total_akhir, bayar, kembalian, voucher, infaq):
        """ 
        Mencetak struk belanja dengan layout rapi mengunakan f-string
        """
        print("\n" + "=" * 40)
        print("        KANTIN SMA IT HSI         ")
        print("=" * 40)
        print(f"1. {nama_barang_1}, {qty_1}pcs @ {harga_1} : {subtotal_1}")
        print(f"2. {nama_barang_2}, {qty_2}pcs @ {harga_2} : {subtotal_2}")
        # print(f"Barang 1      : {nama_barang_1}")
        # print(f"Jumlah (Qty)  : {qty_1:.0f} pcs")
        # print(f"Harga Satuan  : Rp {harga_1:,.0f}")
        # print(f"Jumlah Harga  : Rp {subtotal_1:,.0f}")
        # print(f"Barang 2      : {nama_barang_2}")
        # print(f"Jumlah (Qty)  : {qty_2:.0f} pcs")
        # print(f"Harga Satuan  : Rp {harga_2:,.0f}")
        # print(f"Jumlah Harga  : Rp {subtotal_2:,.0f}")
        print("-" * 40)
        print(f"Subtotal Harga: Rp {total_subtotal:,.0f}")
        print(f"Diskon Member : Rp {diskon:,.0f}")
        print(f"Voucher       : Rp {voucher:,.0f}")
        print(f"Infaq Masjid  : Rp {infaq:,.0f}")
        print("=" * 40)
        print(f"TOTAL AKHIR   : Rp {total_akhir:,.0f}")
        print(f"Tunai         : Rp {bayar:,.0f}")
        print(f"Kembalian     : Rp {kembalian:,.0f}")
        print("=" * 40)
        print('     Syukron wa jazakumullahu khairan     \n')
        
#  Project lanjutan
    


def input_banyak_barang():
    ''' 
    Meminta pengguna memasukkan beberapa barang belanjaan secara berulang.
    Mengembalikan sebuah list, dimana setiap elemennya adalah
    [nama_barang, qty, harga, subtotal] untuk satu jenis barang. 
    batal untuk menghapus item terakhir yg di tambahkan   
    '''
     
    daftar_item = []
    while True:
        nama_mentah = input("\nNama Barang (kosongkan & enter untuk selesai/ ketik -batal- untuk menghapus item terakhir yg di tambahkan): ")
        nama_barang = " ".join(nama_mentah.split()).title()
        
        if nama_mentah.lower() == "batal":
            hapus_barang = daftar_item.pop()
            print(f"barang yg di batalkan {hapus_barang}")
            break
        
        if nama_barang == "":
            break
        
        qty = input_angka_positif("Jumlah       : ")
        if qty is None:
            continue
        
        harga = input_angka_positif("Harga Satuan (Rp): ")
        if harga is None:
            continue
        
        subtotal = qty * harga
        daftar_item.append([nama_barang, qty, harga, subtotal])
        print(f"-> Ditambahkan: {nama_barang} x{qty:.0f} = Rp.{subtotal:,.0f} ")
    
    return daftar_item
     
def simpan_riwayat(nama_file, daftar_item, total_akhir):
    """ 
    Menambahkan (append) satu transaksi ke file riwayat penjualan,
    tanpa menghapus riwayat transaksi sebelumnya.
    """
    
    with open(nama_file, "a") as file:
        file.write("=== Transaksi ===\n")
        for nama, qty, harga, subtotal in daftar_item:
            file.write(f"{nama} x{qty:.0f} @ Rp {harga:,.0f} = Rp {subtotal:,.0f}\n")
        file.write(f"Total Akhir: Rp {total_akhir:,.0f}\n\n")
        
        
def tampilan_ringkasan_harian(nama_file):
    try:
        with open(nama_file) as f:
            isi = f.read
            jumlah = isi.count("Transaksi")
            print(f"Jumlah Transaksi sejauh ini {jumlah} kali")
    except FileNotFoundError:
        print("Buat dulu filenya WOYYY!!!!")

# main 2

def main():
    NAMA_FILE_RIWAYAT = "riwayat_transaksi.txt"
    barang = "list_barang.txt"
    
    print("=== PROGRAM KASIR KANTIN SEKOLAH (Fase 2) ===")
    
    # Loop luar : melayani banyak pembeli, satu per satu
    while True:
        print("\n--- Pembeli Baru ---")
        daftar_item = input_banyak_barang()
        
        
        if not daftar_item: 
            print("Tidak ada barang dicatat untuk pembeli ini")
            print("Anda belum memasukkan barang apaapun!!!")
            continue
        else:
            # Hitung subtotal total dari seluruh barang menggunakn for loop
            subtotal_total = 0
            for item in daftar_item:
                subtotal_total += item[3] #index 3 = subtotal per barang
                   
        
        status_member = input("Apakah santri/member? (ya/tidak): ").strip().lower()
        diskon = hitung_diskon(subtotal_total, status_member)
        total_akhir = subtotal_total - diskon
        
        print(f"\n>> Total Tagihan: Rp {total_akhir:,.0f}")
        bayar = input_angka_positif("Jumlah Uang Di bayarkan (Rp): ")
        
        
        if bayar is not None and bayar >= total_akhir:
            kembalian = bayar - total_akhir
            print(f"Kembalian: Rp {kembalian:,.0f}")
            simpan_riwayat(NAMA_FILE_RIWAYAT, daftar_item, total_akhir)
            print(f"Transkasi tersimpen di '{NAMA_FILE_RIWAYAT}'.")
        else:
            print("Transaksi  dibatalkan (pembayaran kurang/tidak valid)")
            
        jumlah_barang = [ item[0] for item in daftar_item ]
        jumlah_s = ",".join(jumlah_barang)
        with open(barang, 'a') as li:
            li.write(f"--{jumlah_s}\n")
        # print(jumlah_barang)
            
        lagi = input("\nLayani pembeli lagi? (ya/tidak): ")
        if lagi.strip().lower() != "ya":
            tampilan_ringkasan_harian(NAMA_FILE_RIWAYAT)
            print("\n Kasir ditutup. Syukron wa jazaakumullahu khairan  ")
            
            break
        
            
        



#main 1
    
# def main():
      
#         print("==== PROGRAM KASIR KANTIN SEKOLAH ====")
            
#             # sesi 1 input data barang 
#         nama_barang_1 = input('Nama barang                : ')

#         qty_1 = input_angka_positif("Jumlah yang dibeli   : ")
#         if qty_1 is None:
#             return
        
#         harga_1 = input_angka_positif("Harga Satuan (Rp)  : ")
#         if harga_1 is None:
#             return
        
#         nama_barang_2 = input('Nama barang                : ')
        
#         qty_2 = input_angka_positif("Jumlah yang dibeli   : ")
#         if qty_2 is None:
#              return
                
#         harga_2 = input_angka_positif("Harga Satuan (Rp)  : ")
#         if harga_2 is None:
#             return
        
#         status_member = input("Apakah Santri/Member ?  (ya/tidak): ")
        
#         kode_voucher = input("Kode voucher(Tekan enter jika tidak ada): ")
        
#         # infaq
#         infaq = infaq_masjid("Apakah ingin berinfaq ? (ya/tidak) : ")
                   
          
#         # Sesi kalkulasi 
#         subtotal_1 = qty_1 * harga_1
#         subtotal_2 = qty_2 * harga_2
#         total_subtotal = subtotal_1 + subtotal_2
#         diskon = hitung_diskon(total_subtotal, status_member)
#         voucher = hitung_voucher(kode_voucher)
#         total_akhir = total_subtotal - (diskon + voucher) + infaq
        
#         print(f"\n>> Total Tagihan: Rp {total_akhir:,.0f}")
        
#         # Sesi pembayaran 
#         bayar = input_angka_positif("Jumlah Uang Dibayarkan (Rp) : ")
#         if bayar is None:
#             return
        
        
#         # Validasi Pembayaran
#         if bayar < total_akhir:
#             kurang = total_akhir - bayar
#             print(f"❌ Transaksi Gagal! Uang pembayaran kurang Rp {kurang:,.0f} ")
#         else:
#             kembalian = bayar - total_akhir 
#             cetak_struk(nama_barang_1, qty_1, harga_1, nama_barang_2, qty_2, harga_2, total_subtotal, subtotal_1, subtotal_2, diskon, total_akhir, bayar, kembalian, voucher, infaq)
            
# Menjalankan Program utama
if __name__ == "__main__":
    main()