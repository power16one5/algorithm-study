import sys



def sol():
    write = sys.stdout.write
    MOD = 1000000007

    data = open(0).read().splitlines()
    data = list(map(int, data))[1:]

    fac_length = max(data) + 1
    fac = [1] * fac_length
    for i in range(2, fac_length):
        fac[i] = fac[i - 1] * i % MOD

    inv_length = (fac_length >> 1) + 2
    inv, inv_fac = [1] * inv_length, [1] * inv_length
    for i in range(2, inv_length):
        inv[i] = (-(MOD // i) * inv[MOD % i]) % MOD
        inv_fac[i] = inv_fac[i - 1] * inv[i] % MOD

    for n in data:
        if n & 1: 
            write("0\n")
        else:
            n_half = n >> 1 
            write(f"{(fac[n] * inv_fac[n_half] % MOD) * inv_fac[n_half + 1] % MOD}\n")

    
sol()
