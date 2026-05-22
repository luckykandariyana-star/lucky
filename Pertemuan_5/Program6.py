data_nilai = {}

jumlah = int(input("Masukkan jumlah siswa: "))

for i in range(jumlah):
    print(f"\nData siswa ke-{i+1}")
    nama = input("Masukkan nama siswa: ").lower()
    nilai = int(input("Masukkan nilai siswa: "))
    data_nilai[nama] = nilai
print("\nData berhasil disimpan.")
print("Isis dictionary:", data_nilai)

cari_nama = input("\nMasukkan nama siswa yang ingin dicari: ").lower()

if cari_nama in data_nilai:
    nilai = data_nilai[cari_nama]
    print("\nNama ditemukan:", cari_nama)
    print("Nilai:", nilai)

    if nilai >= 75:
        print("Status: Lulus")
    else:
        print("Status: Tidak Lulus")
else:
    print("\nNama siswa tidak ditemukan")