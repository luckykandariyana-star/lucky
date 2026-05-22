menu_makanan = ["bakso", "soto", "mie ayam", "nasi goreng"]
                
while True:
    cari_menu = input("\nMasukkan nama makanan yang dicari (atau ketik 'keluar)")
    
    if cari_menu == "keluar":
        print("program selesai")
        break
    ditemukan = False
    for menu in menu_makanan:
        if menu == cari_menu:
            ditemukan = True
            print("Menu ditemukan:", menu)

            if menu == "bakso":
                print("Harga: Rp15.000")
            elif menu == "soto":
                print("Harga: Rp12.000")
            elif menu == "mie ayam":
                print("Harga: Rp13.000")
            else:
                print("Harga: 14.000")
            break

    if ditemukan == False:
        print("Menu tidak ditemukan")