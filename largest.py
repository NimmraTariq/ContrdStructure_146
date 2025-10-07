a = float (input ("Masukan Angka pertama: "))
b = float (input ("Masukan Angka kedua: "))
c = float  (input ("Masukan Angka ketiga: "))

if a > b and a>c:
    largest = a
elif b > a and b>c :
    largest = b
elif c>a and c>b:
    largest = c
else:
    print (" Tidak ada nilai terbesar")
   
print ("Angka terbesar adalah", largest)

    