# Nama: Ray Immanuel Darmawan
# NIM: 2504596
# Kelas: 1A

# Sebuah program yang membaca 3 nilai ujian: tugas, UTS, dan UAS. Tentukan hasil evaluasi dengan ketentuan:
# Jika rata-rata >= 70, maka:
    # Jika semua nilai >= 60, maka "<nama> kamu LULUS tanpa remedial".
    # Jika salah satu nilai < 60, maka "<nama> kamu LULUS dengah remedial".
# Jika rata-rata < 70, maka:
    # Jika rata-rata >= 50, maka "<nama> kamu TIDAK LULUS, boleh remedial".
    # Jika rata-rata < 50, maka "<nama> kamu TIDAK LULUS dan tidak boleh remedial".
namaMahasiswa = input("Masukkan nama: ")
nilaiTugas = int(input("Masukkan nilai tugas: "))
nilaiUTS = int(input("Masukkan nilai UTS: "))
nilaiUAS = int(input("Masukkan nilai UAS: "))
rataRataNilai = (nilaiTugas + nilaiUTS + nilaiUAS) / 3

if (nilaiTugas > 100 or nilaiUTS > 100 or nilaiUAS > 100):
    print("Kayanya ada nilai yang lebih dari 100, masukkan nilai yang benar!")
elif (nilaiTugas <= 100 and nilaiUTS <= 100 and nilaiUAS <= 100):
    if (rataRataNilai >= 70):
        if (nilaiTugas >= 60 and nilaiUTS >= 60 and nilaiUAS >= 60):
            print(f"{namaMahasiswa} kamu LULUS tanpa remedial")
        elif (nilaiTugas >= 60 or nilaiUTS >= 60 or nilaiUAS >= 60):
            print(f"{namaMahasiswa} kamu LULUS dengan remedial")
        else:
            print("Nilai tidak terdefinisi")
    elif (rataRataNilai < 70):
        if (rataRataNilai >= 50):
            print(f"{namaMahasiswa} kamu TIDAK LULUS, boleh remedial")
        elif (rataRataNilai < 50):
            print(f"{namaMahasiswa} kamu TIDAK LULUS dan tidak boleh remedial")
        else:
            print("Nilai tidak terdefinisi")
    else:
        print("Sepertinya rata-rata nilainya > 100")
else:
    print("Nilai tidak terdefinisi")