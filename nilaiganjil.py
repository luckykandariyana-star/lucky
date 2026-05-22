print("===================================================")
print("NAMA : LUCKY KANDARIYANA NUGRAHA")
print("NIM : 41037006251034")
print("===================================================")

n = int(input("Input jumlah bilangan (N) = "))

total_ganjil = 0

for i in range(n):
    bilangan = int(input(f"Input bilangan ke-{i + 1} = "))
    
    if bilangan % 2 != 0:
        total_ganjil += bilangan

print("Total bilangan ganjil adalah =", total_ganjil)