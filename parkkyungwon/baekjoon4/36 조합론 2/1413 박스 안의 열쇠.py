import math



def sol():
    N, M = map(int, input().split())

    dp = [0] * (M + 1)
    dp[1] = 1

    for i in range(1, N):
        for j in range(min(i + 1, M), 0, -1):
            dp[j] = dp[j - 1] + i * dp[j]

    nomor = sum(dp)
    demon = math.factorial(N)
    gcd = math.gcd(nomor, demon)

    print(f"{nomor // gcd}/{demon // gcd}")


sol()
