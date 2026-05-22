print("NAMA  : LUCKY KANDARIYANA NUGRAHA")
print("NIM   : 41037006251034")
print("KELAS : REGULER A.2/1\n")

print("======================================================")
print("===============PROGRAM REKAP NILAI====================")
print("======================================================\n")

nilai = [85, 70, 95, 60, 75]

nilai_urut = sorted(nilai, reverse=True)
print("Nilai setelah diurutkan (tertinggi ke terendah):", nilai_urut)

if 75 in nilai_urut:
    posisi = nilai_urut.index(75) + 1  
    print("Nilai 75 ditemukan pada posisi ke-", posisi)
else:
    print("Nilai 75 tidak ditemukan")

def prosedur_cek_lulus(data_nilai):
    print("\nStatus Kelulusan:")
    for i, n in enumerate(data_nilai):
        if n >= 70:
            print(f"Siswa ke-{i+1} dengan nilai {n}: LULUS")
        else:
            print(f"Siswa ke-{i+1} dengan nilai {n}: TIDAK LULUS")

prosedur_cek_lulus(nilai)