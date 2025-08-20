# jumlah_siswa = 0
# data = int(input('masukan jumlah siswa:'))
# data_nilai = []
data_nilai = []
def input_nilai():
    data = int(input('masukan jumlah siswa:'))
    for i in range(data):
        nilai_siswa = int(input(f'masukan nilai siswa ke{i+1}: '))
        data_nilai.append(nilai_siswa)

def rata_rata():
    #menghitung rata rata
    return sum(data_nilai)/len(data_nilai)

while True:
    print('===WELCOME SELAMAT DATANG!!!!===')
    print('---'*32)
    #progam
    input_nilai()
    hasil = rata_rata()
    print(f'ini hasil rata ratanya = {hasil}')

    islanjur = input('y/n')
    if islanjur == 'n':
        break
print('progam selesai,THANKSS!!!!')
        
