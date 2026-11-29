# Brute force: DP po duljini riječi i stanju "najdulji sufiks dosad napisane riječi koji je prefiks od s".
# Prijelazi se računaju potpuno naivno (usporedbom stringova), bez prefiks-funkcije.
# dp[j] = broj riječi trenutne duljine koje još ne sadrže s i čiji je najdulji sufiks = prefiks od s duljine j.
# Dobre riječi duljine k su točno one koje u k-tom koraku prvi put dođu u stanje n.  O(m * n * 26).
import sys

def main():
    data = sys.stdin.read().split()
    n, m, s = int(data[0]), int(data[1]), data[2]
    MOD = 998244353
    letters = sorted(set(s))
    other = 26 - len(letters)            # slova koja se ne pojavljuju u s uvijek vode u stanje 0
    nxt = [[0] * len(letters) for _ in range(n)]
    for j in range(n):
        for ci, c in enumerate(letters):
            t = s[:j] + c
            k = min(len(t), n)
            while k > 0 and t[len(t) - k:] != s[:k]:
                k -= 1
            nxt[j][ci] = k
    dp = [0] * n
    dp[0] = 1
    good = 0
    for _ in range(m):
        nd = [0] * n
        good = 0
        for j in range(n):
            v = dp[j]
            if not v:
                continue
            nd[0] = (nd[0] + v * other) % MOD
            for ci in range(len(letters)):
                k = nxt[j][ci]
                if k == n:
                    good = (good + v) % MOD
                else:
                    nd[k] = (nd[k] + v) % MOD
        dp = nd
    print(good % MOD)

main()
