# Nama: Ray Immanuel Darmawan
# NIM: 2504596
# Kelas: 1A

# Buatlah program untuk pengecekan bilangan ganjil/genap dan positif/negatif
x = int(input("Masukkan sebuah bilangan untuk dicek: "))
if (x % 2 == 0):
    if (x >= 0):
        print(f"{x} adalah bilangan positif genap")
    else:
        print(f"{x} adalah bilangan negatif genap")
else:
    if (x >= 0):
        print(f"{x} adalah bilangan positif ganjil")
    else:
        print(f"{x} adalah bilangan negatif ganjil")