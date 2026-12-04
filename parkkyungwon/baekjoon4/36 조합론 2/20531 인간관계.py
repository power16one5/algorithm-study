import sys



class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.count = n

    def find(self, x):
        if self.parent[x] < x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return

        if self.parent[root_x] < self.parent[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_x] = root_y

        self.count -= 1



def sol():
    readline = sys.stdin.readline
    write = sys.stdout.write
    MOD = 1000000007
    
    N, M = map(int, readline().split())
    N1 = N + 1

    dp = [0] * N1
    dp_sum = [0] * N1
    dp[1], dp_sum[1] = 1, 1

    for i in range(2, N1):
        for j in range(N, 1, -1):
            dp[j] = (dp[j - 1] + dp[j] * j) % MOD

        dp_sum[i] = sum(dp) % MOD

    uf = UnionFind(N1)

    for _ in range(M):
        a, b = map(int, readline().split())
        uf.union(a, b)
        write(f"{dp_sum[uf.count - 1]}\n")
    

sol()
