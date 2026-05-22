hari = ("senin", "selasa", "rabu", "kamis", "jumat", "sabtu", "minggu")

cari_hari = input("Masukkan nama hari: ").lower()

ditemukan = False

for h in hari:
    if h == cari_hari:
        ditemukan = True
        print("Hari ditemukan:", h)

        if h == "sabtu" or h == "minggu":
            print("Termasuk: Akhir pekan")
        else:
            print("Termasuk: Hari kerja")
        break

if ditemukan == False:
    print("Hari tidak ditemukan")