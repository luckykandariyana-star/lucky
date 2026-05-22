data_nilai = {
    "andi": 85,
    "budi": 70,
    "citra": 95,
    "dina": 60
}

nama = input("Masukkan nama siswa: ").lower()

ditemukan = False

for siswa in data_nilai:
    if siswa == nama:
        ditemukan = True
        nilai = data_nilai[siswa]

        print("Nama siswa :", siswa)
        print("Nilai      :", nilai)

        if nilai >= 85:
            print("Predikat   : A")
        elif nilai >= 75:
            print("Predikat   : B")
        elif nilai >= 65:
            print("Predikat   : C")
        else:
            print("Predikat   : D")
        break

if ditemukan == False:
    print("Data siswa tidak ditemukan")