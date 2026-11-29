# Brute force: cnt[i][k] = broj podjela prefiksa S[:i] na točno k skoro prefiksa od T,
# skoro prefiks se provjerava izravnim brojanjem razlika. O(|S|^3).
import sys
S, T = sys.stdin.read().split()
MOD = 998244353
n = len(S)

def skoro(p):
    if len(p) > len(T):
        return False
    return sum(1 for x, y in zip(p, T) if x != y) <= 1

cnt = [[0] * (n + 1) for _ in range(n + 1)]
cnt[0][0] = 1
for i in range(n):
    for j in range(i + 1, n + 1):
        if skoro(S[i:j]):
            for k in range(n):
                if cnt[i][k]:
                    cnt[j][k + 1] += cnt[i][k]
print(sum(cnt[n][k] * k * k for k in range(n + 1)) % MOD)
