n= int (input("Masukkan nilai n untuk bats derat Fibanacci:"))

a,b = 0, 1

print (" Derat Fibonacci hingga ", n, ":")

while a <= n:
    print(a, end= " ")
    a, b = b, a + b