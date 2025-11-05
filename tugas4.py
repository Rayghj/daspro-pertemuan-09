# Nama: Ray Immanuel Darmawan
# NIM: 2504596
# Kelas: 1A

# Buatlah program untuk memprediksi sesorang apakah dia bisa jadi model catwalk.
# ketentuannya adalah:
# Wanita/pria berumur 18-25 tahun
# Tinggi badan 170 (Wanita), dan 175 (Pria)
# Memiliki pengetahuan luas dengan memiliki IQ minimal 130

gender = input("Jenis Kelamin Kamu (Wanita/Pria): ")
umur = int(input("Masukkan umur Kamu: "))
tinggi = int(input("Masukkan tinggi badan Kamu dalam centimeter: "))
nilaiIQ = int(input("Masukkan IQ Kamu: "))
if (gender == "Wanita"):
    if (umur >= 18 and umur <= 25 and tinggi >= 170 and nilaiIQ >= 130):
        print(f"Kamu sebagai {gender} pantas menjadi model catwalk karena kamu memenuhi semua syarat!")
    else:
        print(f"Kamu sebagai {gender} tidak pantas menjadi model catwalk karena salah satu dari keempat kriteria tidak terpenuhi!")
elif (gender == "Pria"):
    if (umur >= 18 and umur <= 25 and tinggi >= 175 and nilaiIQ >= 130):
        print(f"Kamu sebagai {gender} pantas menjadi model catwalk karena kamu memenuhi semua syarat!")
    else: 
        print(f"Kamu sebagai {gender} tidak pantas menjadi model catwalk karena salah satu dari keempat kriteria tidak terpenuhi!")
else:
    print(f"Kamu bukan manusia karena tidak memiliki gender")