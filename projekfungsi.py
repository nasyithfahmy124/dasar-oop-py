def input_user():
    nama = input(' masukan nama siswa:')
    tugas = int(input("masukan nilai tugas siswa :"))
    uts = int(input("masukan nilai uts siswa :"))
    uas = int(input("masukan nilai uas siswa :"))
    return nama,tugas,uts,uas

def hitung_nilai_akhir(tugas, uts, uas):
    nilai_akhir = (tugas * 0.3) + (uts * 0.3) + (uas * 0.4)
    return nilai_akhir 
data_template = {
    'nama' : '',
    'tugas' :0,
    'uts' : 0 ,
    'uas' : 0,
    'kategori' : ''
}

final = {}
def data_final (nama,uts,tugas,uas):
    new = data_template.copy()
    new['nama'] = nama
    new['tugas'] = tugas
    new['uts'] = uts
    new['uas'] = uas
    
    final['nama'] = new

    for key in final:
        nama = final[key]['nama']
        tugas = final[key]['tugas']
        uts = final[key]['uts']
        uas = final[key]['uas']
        print(f"nama = {nama} tugas = {tugas} uts = {uts} uas = {uas}")



def kategori_nilai (nama,total):
    # >= 85 : "Sangat Baik"
    # >= 70 : "Baik"
    # >= 60 : "Cukup"
    # < 60  : "Perlu belajar lebih giat"
    if total >= 85:
        print(f"{nama} mendapatkan nilai sangat baik")
    elif total >= 70:
        print(f"{nama} mendapatkan nilai  baik")
    elif total >= 60:
        print(f"{nama} mendapatkan nilai cukup  baik")
    elif total < 70:
        print(f"{nama} mendapatkan nperlu belajar dengan giat")



while True:
    print("===WELCOME!!!!===")
    print('--'*35)

    nama,tugas, uts, uas = input_user()
    total = hitung_nilai_akhir(tugas, uts, uas)


    data_final (nama,uts,tugas,uas)
    kategori_nilai(nama,total)

    islanjut = input("apakah mau lanjut??(y/n)")
    if islanjut == "n":
        break
print("PROGAM SELESAI,THANKSS!!!")

