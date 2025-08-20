tempplate = {
    'nama':'',
    'kelas':0,
    'nilai':0
}
semua = {}
totsl = 0
while True:
    print("====WELCOME====")
    nama = input("masukan nama siswa\t:")
    kelas = int(input("masukan kelas siswa\t:"))
    nilai = int(input("masukan nilai siswa\t:"))

    baru = tempplate.copy()
    baru['nama'] = nama
    baru['kelas'] = kelas
    baru["nilai"] = nilai

    semua[nama] = baru
    totsl += nilai
    isLanjut = input('apakah masih lanjut (y/n?)')

    if isLanjut.lower() == "n":
        break

print('====DATA SISWA====')
for isi in semua:
    nama = semua[isi]['nama']
    kelas = semua[isi]['kelas']
    nilai = semua[isi]['nilai']
    print(f"nama : {nama}")
    print(f"kelas : {kelas}")
    print(f"nilai : {nilai}")
    print("--"*30)
print('======RATA RATA NILAI')
rata = totsl/len(semua)
print(f"rata rata nilai siswa adalaah\n:{rata}")

print("progam selesai")
    