def input_nilai():
    while True:
        try:
            n = int(input("Berapa banyak nilai yang akan diinput? "))
            if n <= 0:
                print("Jumlah nilai harus lenih dari 0.")
            else:
                break
        except valueError:
            print("input harus berupa angka bulat. coba lagi.")

            nilai = []
            for i in range(n):
                while true:
                    try:
                        v = int(input(f"masukkan nilai ke-(i + i) (0-100): "))
                        if 0 <= v <= 100:
                            nilai.append(v)
                            break
                        else:
                            print("Nilai tidak valid! Harus antara 0-100.")
                        except VelueError:
print("Input harus berupa angka> Coba lagi.")
return input_nilai

def tampilkan nilai(nilai):
if not nilai:
    print("Belum ada nilai yang dimasukkan.")
else:
    print("Daftar nilai siswa:")
for i, v in enumerate(nilai, start=1):
    print(f"Nilai ke-(i): (v)")

    def urutkan_nilai_ascending(nilai):
/        return sorted(nilai)    
