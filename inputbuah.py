print("==============================================")
print("NAMA : LUCKY KANDARIYANA NUGRAHA")
print("NIM : 41037006251034")
print("==============================================") 

n = int(input("Masukkan jumlah buah: "))

buah = []

for i in range(n):
    nama = input(f"Masukkan nama buah ke-{i + 1} : ")
    buah.append(nama)

cari = input("\nMasukkan nama buah yang ingin dicari: ")

ditemukan = False
for i in range(n):
    if buah[i] == cari:
        print(f'Buah "{cari}" ditemukan pada indeks ke-{i + 1}')
        ditemukan = True
        break

if not ditemukan:
    print(f'Buah "{cari}" tidak ditemukan.')

buah.sort()

print("\nDaftar buah setelah diurutkan berdasarkan abjad:")
for i in range(n):
    print(f"{i + 1}. {buah[i]}")