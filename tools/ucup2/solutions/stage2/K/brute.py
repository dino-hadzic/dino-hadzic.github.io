# Brute force: DP po studentima, stanje = broj studenata na svakom kolegiju.
import sys

def main():
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    p = 2
    c = []
    for _ in range(n):
        c.append([int(x) for x in data[p:p + k]])
        p += k
    a = [int(x) for x in data[p:p + k]]
    dp = {tuple([0] * k): 0}
    for i in range(n):
        nd = {}
        for st, val in dp.items():
            for j in range(k):
                if st[j] < a[j]:
                    ns = st[:j] + (st[j] + 1,) + st[j + 1:]
                    v = val + c[i][j]
                    if ns not in nd or v < nd[ns]:
                        nd[ns] = v
        dp = nd
    print(min(dp.values()))

main()
