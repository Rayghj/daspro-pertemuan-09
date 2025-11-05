# Nama: Ray Immanuel Darmawan
# NIM: 2504596
# Kelas: 1A

# Buatlah program untuk pengecekan bilangan ganjil/genap dan positif/negatif
x = int(input("Masukkan sebuah bilangan untuk dicek: "))
y = x

if (x % 2 == 0):
    jenis = "genap"
elif (x % 2 != 0):
    jenis = "ganjil"
elif (x == 0):
    jenis = "nol"
else:
    jenis = "invalid"
if (x > 0):
    sifat = "positif"
elif (x < 0):
    sifat = "negatif"
elif (x == 0):
    sifat = "nol"
else:
    sifat = "invalid"
if jenis == "nol" and sifat == "nol":
    print("0 bukan bilangan ganjil maupun genap, serta bukan bilangan positif maupun negatif")
elif jenis == "invalid" or sifat == "invalid":
    print("Input tidak valid")
else:
    print(f"{y} adalah bilangan {jenis} dan {sifat}")