data_kontak = {}
def tambah_kontak(nama, nomor):
    nama = input('masukan nama:')
    nomor = int(input('masukannno'))
    data_kontak['nama'] = nama
    data_kontak['nomor'] = nomor

def lihat_kontak():
    return data_kontak


while True:
    print('===WELCOME DI PROGAM KONTAK ===')
    print('---'*29)
    nama,nomor = tambah_kontak()
    a = lihat_kontak
    print(a)

    islanjut = input("apakah mau lanjut??(y/n)")
    if islanjut == "n":
        break