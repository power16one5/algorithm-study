def sol():
    n = int(input())

    a, b = 1, 0
    for i in range(1, n):
        a, b = b, (i * (a + b)) % 1000000000

    print(b)


sol()
