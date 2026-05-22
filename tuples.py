print("##############################################")
print("   Pembuatan tupple dengan nama tuppleKU")
tuppleKU = ("Halo", 90, 45, "Selamat Siang", "Belajar")
print("##############################################")

print("====================pencetakan tupple====================")
print(tuppleKU)
print("=========================================================")

print("Nilai indeks elemen 'Selamat Siang' = ", end="")
print(tuppleKU.index("Selamat Siang"))

print("Jumlah elemen tuppleKU =", len(tuppleKU))

print("")
print("Pengambilan sebuah elemen tupple")
print("Isi tupple indeks ke-2 \t=", tuppleKU[2])
print("Isi tupple indeks ke-3 \t=", tuppleKU[-3])

print("")
print("Slicing indeks 1 s.d indeks 2 =", tuppleKU[1:3])

print("\nIterasi terhadap tupple:")
for i in tuppleKU:
    print(i, end=" ")
print("\n##############################################")