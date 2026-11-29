# Izravno dinamičko programiranje: dp[t][j] = broj nizova tečajeva ukupne cijene t i ukupne promjene IQ-a j.
import sys
MOD = 998244353
data = sys.stdin.read().split()
m = int(data[0])
courses = [(int(data[1 + 3 * i]), int(data[2 + 3 * i]), int(data[3 + 3 * i])) for i in range(m)]
n, k = int(data[1 + 3 * m]), int(data[2 + 3 * m])
dp = [dict() for _ in range(n + 1)]
dp[0][0] = 1
for t in range(1, n + 1):
    cur = {}
    for c, d, cnt in courses:
        if c > t or cnt == 0:
            continue
        for j, v in dp[t - c].items():
            cur[j + d] = (cur.get(j + d, 0) + v * cnt) % MOD
    dp[t] = cur
print('\n'.join(str(sum(v for j, v in dp[t].items() if j >= k) % MOD) for t in range(1, n + 1)))
