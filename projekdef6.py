# data_barang = {}
# def input_barang(nama,harga):
#     data_barang[nama] = harga
#     return data_barang
# def lihat_daftar():
#     for key,value in data_barang.items():
#         print(f'{key}   :   {value}')
# def hapus_barang():
#     hapus = input('masukan nama yang mau hapus:')
#     if hapus in data_barang:
#         del data_barang[hapus]
#         print(f'data barang {hapus} berhasil di hapus')
#     else:
#         print('data barang tidak di temukan')
# def total():
#     harga = sum(data_barang.values())
#     print(f'ini total harga barang : {harga}')

# while True:
#     print('===WELCOME KIDSS===')
#     print('---'*25)
#     print('1.Tambah barang')
#     print('2.Lihat daftar barang')
#     print('3.hapus barang')
#     print('4.Lihat total barang')
#     print('5.keluar')
    
#     pilih = input('mau pilih no berapa(1-4) :')
#     if pilih == '1':
#         nama = input(f'apa nama barang :')
#         harga = int(input('berapa harga barangnya :'))
#         data = input_barang(nama,harga)
#     elif pilih == '2':
#         lihat_daftar()
#     elif pilih == '3':
#         hapus_barang()
#     elif pilih == '4':
#         total()
#     elif pilih == '5':
#         break
# print('PROGAM SELESAI,THANKS!!!')

import random

# Daftar kata yang akan ditebak
daftar_kata = [
    "python", "komputer", "hangman", "program", 
    "algoritma", "database", "internet", "network",
    "variable", "fungsi"
]

def pilih_kata():
    """Memilih kata acak dari daftar"""
    return random.choice(daftar_kata)

def tampilkan_progress(kata, huruf_benar):
    """Menampilkan kata dengan huruf yang sudah ditebak"""
    tampil = ""
    for huruf in kata:
        if huruf in huruf_benar:
            tampil += huruf + " "
        else:
            tampil += "_ "
    return tampil.strip()

def cek_menang(kata, huruf_benar):
    """Cek apakah semua huruf sudah ditebak"""
    for huruf in kata:
        if huruf not in huruf_benar:
            return False
    return True

def game_hangman():
    kata = pilih_kata()
    huruf_benar = []
    huruf_salah = []
    nyawa = 6  # jumlah kesalahan maksimal

    print("=== SELAMAT DATANG DI GAME TEBAK KATA (HANGMAN) ===")
    print(f"Kata terdiri dari {len(kata)} huruf.")

    while nyawa > 0:
        print("\nKata: ", tampilkan_progress(kata, huruf_benar))
        print(f"Huruf salah: {', '.join(huruf_salah)}")
        print(f"Nyawa tersisa: {nyawa}")

        tebakan = input("Tebak huruf: ").lower()

        # Validasi input
        if len(tebakan) != 1 or not tebakan.isalpha():
            print("Masukkan satu huruf saja!")
            continue

        # Cek apakah huruf sudah ditebak sebelumnya
        if tebakan in huruf_benar or tebakan in huruf_salah:
            print("Huruf ini sudah ditebak sebelumnya.")
            continue

        # Cek tebakan
        if tebakan in kata:
            print(f"Benar! Huruf '{tebakan}' ada di kata.")
            huruf_benar.append(tebakan)
        else:
            print(f"Salah! Huruf '{tebakan}' tidak ada di kata.")
            huruf_salah.append(tebakan)
            nyawa -= 1

        # Cek kondisi menang
        if cek_menang(kata, huruf_benar):
            print("\nSELAMAT! Kamu berhasil menebak kata:", kata)
            break

    # Jika nyawa habis
    if nyawa == 0:
        print("\nGAME OVER! Nyawa habis.")
        print("Kata yang benar adalah:", kata)

# Jalankan game
game_hangman()
