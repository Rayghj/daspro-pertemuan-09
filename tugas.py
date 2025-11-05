# Nama: Ray Immanuel Darmawan
# NIM: 2504596
# Kelas: 1A

# Buatlah program untuk pengecekan bilangan ganjil/genap
x = int(input("Masukkan sebuah bilangan untuk dicek: "))
if (x % 2 == 0):
    print(f"{x} adalah bilangan genap")
elif (x % 2 != 0):
    print(f"{x} adalah bilangan ganjil")
elif (x == 0):
    print("0 bukan bilangan ganjil maupun genap")
else:
    print("Input tidak valid")