print("===================================================")
print("            PROGRAM MENAMBAH ISI LIST")
print("        nama = ['Asep', 'Ujang', 'Jajang']")
print("===================================================\n")

nama = ['Asep', 'Ujang', 'Jajang']

print("mengakses dan mencetak seluruh isi list")
print(nama)
print("===================================================\n")

print("menambah list setelah indeks terakhir")
nama.append('Lucky')
print(nama)
print("===================================================\n")

print("menambah list di indeks tertentu")
nama.insert(1, 'syahrul')
print(nama)
print("===================================================\n")

print("menambah list dengan list setelah indeks terakhir")
nama.extend(['Bu yeni', 'UST Irwan'])
print(nama)
print("===================================================\n")