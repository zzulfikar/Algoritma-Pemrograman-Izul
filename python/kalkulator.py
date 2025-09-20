#buatlah program kalkulator sederhana dengan 4 operasi dasar (tambah, kurang, kali, bagi)

print("==================)")
print("Numerare Numerus")
print("==================)")

print("powered by:")
print("Muhammad Satria Zulfikar_241011401757 \n")

print("===============")
print("Pilihan Operasi")
print("1. Tambah")
print("2. Kurang")
print("3. Bagi")
print("4. Kali")
print("===============")

operasi = int(input("Masukan Pilihan Operasi (1/2/3/4) : "))

if operasi == 1:
    x = int (input("Masukan Nilai Pertama : "))
    y = int (input("Masukan Nilai Kedua : "))
    z = x + y
    print("Hasilnya adalah : ", x, "+", y, "=", z)
    print("Terima Kasih Telah Menggunakan Program Ini")

elif operasi == 2:
    x = int (input("Masukan Nilai Pertama : "))
    y = int (input("Masukan Nilai Kedua : "))
    z = x - y
    print("Hasilnya adalah : ", x, "-", y, "=", z)
    print("Terima Kasih Telah Menggunakan Program Ini")

elif operasi == 3:
    x = float (input("Masukan Nilai Pertama : "))
    y = float (input("Masukan Nilai Kedua : "))
    z = x / y
    print("Hasilnya adalah : ", x, "/", y, "=", z)
    print("Terima Kasih Telah Menggunakan Program Ini")    

elif operasi == 4:
    x = int (input("Masukan Nilai Pertama : "))
    y = int (input("Masukan Nilai Kedua : "))
    z = x * y
    print("Hasilnya adalah : ", x, "x", y, "=", z)
    print("Terima Kasih Telah Menggunakan Program Ini")
    