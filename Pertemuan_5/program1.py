nama_mahasiswa = ["andi", "budi", "citra", "dina"]
nilai_mahasiswa = [80, 65, 90, 70]

cari_nama = input("Masukkan nama mahasiswa yang dicari: ").lower()

ditemukan = False

for i in range(len(nama_mahasiswa)):
    if nama_mahasiswa[i] == cari_nama:
        ditemukan = True
        print("Nama ditemukan:", nama_mahasiswa[i])
        print("Nilai:", nilai_mahasiswa[i])

        if nilai_mahasiswa[i] >= 75:
            print("Status: Lulus")
        else:
            print("Status: Tidak lulus")
        break

if ditemukan == False:
    print("Nama mahasiswa tidak ditemukan")