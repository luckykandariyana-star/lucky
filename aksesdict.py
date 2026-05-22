# AKSES DICTIONARY
dataku = {"nim": "98573920", "nama":"Fay", "IPK": 3.60}

# AKSES DAN CETAK SELURUH ISI DICTIONARY
print(dataku)
print("")

# MENCETAK SALAH SATU ISI KUNCI
print(dataku['nama'])
print("")

# AKSES SALAH SATU ISI KUNCI DAN SIMPAN KE VARIABEL
namamhs = dataku['nama']
print(namamhs)
print("")

# AKSES SALAH SATU ISI KUNCI DAN SIMPAN KE VARIABEL TANPA RAISE ERROR
keterangan = dataku.get('ket')
print(keterangan)
print("")

# AKSES SALAH SATU ISI KUNCI DENGAN NILAI DEFAULT
keterangan = dataku.get('ket', 'lulus')
print(keterangan)
print("")

# MENGETAHUI PANJANG DICTIONARY
print("Panjang dictionary dataku =", len(dataku))
print("")

# MENGETAHUI KUNCI-KUNCI DICTIONARY
print(dataku.keys())
print("")

# MENDAPATKAN SETIAP ITEM ISI KUNCI PADA DICTIONARY
print(dataku.values())
print("")

# MENDAPATKAN PASANGAN DARI SETIAP ITEM ISI KUNCI
print(dataku.items())
print("")