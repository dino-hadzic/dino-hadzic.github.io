# Brute force: izravno po definiciji, DP po elementima skupa S.
# dp[j] = zbroj umnožaka svih j-članih podskupova dosad obrađenih elemenata (mod p).
# Složenost O(p * t) – samo za male p.
import sys

p, k, t = map(int, sys.stdin.read().split())
dp = [0] * (t + 1)
dp[0] = 1
for x in range(1, p):
    if x == k:
        continue
    for j in range(t, 0, -1):
        dp[j] = (dp[j] + dp[j - 1] * x) % p
print(dp[t] % p)
