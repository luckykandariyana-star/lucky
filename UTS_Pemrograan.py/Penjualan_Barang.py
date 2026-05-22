print("NAMA  : LUCKY KANDARIYANA NUGRAHA")
print("NIM   : 41037006251034")
print("KELAS : REGULER A.2/1\n")

print("======================================================")
print("===============PROGRAM PENJUALAN BARANG===============")
print("======================================================\n")

nama_barang = input("Nama barang  : ")
harga_barang = int(input("Harga barang : "))
jumlah_beli = int(input("Jumlah beli  : "))

total_pembelian = harga_barang * jumlah_beli
print("Total pembelian  :", total_pembelian)

pembayaran = int(input("Pembayaran : "))

kembalian = pembayaran - total_pembelian

if kembalian > 0:
    print("Kembalian :", kembalian)
elif kembalian == 0:
    print("Kembalian : 0")
else:
    print("Uang kurang :", abs(kembalian))