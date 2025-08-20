# def ckeF(c):
#     F = (c *1.8)+32
#     return F
# def ckeK(c):
#     K = c + 173.15
#     return K

# while  True:
#     print('===PERUBAHAN CELCIUS===')
#     print('--'*30)
#     pilih = input('mau K atau F?(F/k)')
#     if pilih == 'k':
#         celcius = int(input('suhu berapa C??'))
#         hasil = ckeK(celcius)
#         print(f'hasil perubahan C ke {pilih} kelvin yaitu sebesar : {hasil}')
#     elif pilih == 'f':
#         celcius = int(input('suhu berapa C??'))
#         hasil = ckeF(celcius)
#         print(f'hasil perubahan C ke {pilih} Farenheit yaitu sebesar : {hasil}')
#     else:
#         print('opsi tidak ada!,pilih opsi yang benar(F/K)')
#         continue
#     islanjut = input("apakah mau lanjut??(y/n)")
#     if islanjut == "n":
#         break

# data_barang = {}
# def tambah_barang(nama, harga):
#     data_barang[nama] = harga
#     return data_barang

# def total_barang():
#     total = 0
#     for harga in data_barang.values():
#         total += harga
#     return total

# while True:
#     print('===PROGAM DATA BARANG===')
#     print('--'*30)

#     berapax = int(input('mau tambah barapa kali?'))
#     for i in range(berapax):
#         nama = input(f'apa nama barangn ke-{i+1} :')
#         harga = int(input(f'berapa harga nya? : '))
#         hasil = tambah_barang(nama, harga)
#     print('ini data barangnya')
#     for key,value in data_barang.items():
#         print(f'{key}  :  {value}')
#     total = total_barang()
#     print(f"ini adalah total barang nya : {total}")

#     islanjut = input("apakah mau lanjut??(y/n)")
#     if islanjut == "n":
#         break
# print("PROGAM SELESAI,THANKSS!!!")


kontak = {}
def tambah_kontak():
    nama = input('nama kontak:')
    nomer = int(input('berapa nomer teleponnya:'))
    kontak[nama] = nomer
    return kontak

while True:
    print('===WELCOME===')
    print('---'*15)
    input_kontak = tambah_kontak()
    print(input_kontak)

    print('ini data kontak')
    for key,value in kontak.items():
        print(f'{key} : {value}')
    islanjut = input("apakah mau lanjut??(y/n)")
    if islanjut == "n":
        break
print("PROGAM SELESAI,THANKSS!!!")
   

