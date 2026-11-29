# Brute force: doslovna simulacija pravila iz zadatka nad svim mogućim potezima.
# Stanje je popis težina trenutnih mačaka slijeva nadesno (položaji nisu bitni, bitan je
# samo poredak). Jedan vjetar: biramo prvu mačku koju vjetar susretne, smjer i koliko će
# spajanja napraviti prije gašenja; mačka se gura samo dok joj je težina <= snage vjetra.
# Pretražujemo sva dostižna stanja (uključujući djelomična spajanja i vjetrove iz sredine).
import sys

def main():
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    w = tuple(int(x) for x in data[2:2 + n])
    s = [int(x) for x in data[2 + n:2 + n + k]]
    stanja = {w}
    for snaga in s:
        nova = set(stanja)
        for st in stanja:
            m = len(st)
            for i in range(m):
                # prema istoku: mačka i gura se na i+1, i+2, ...
                cur = list(st)
                j = i
                while j + 1 < len(cur) and cur[j] <= snaga:
                    cur[j:j + 2] = [cur[j] + cur[j + 1]]
                    nova.add(tuple(cur))
                # prema zapadu: mačka i gura se na i-1, i-2, ...
                cur = list(st)
                j = i
                while j - 1 >= 0 and cur[j] <= snaga:
                    cur[j - 1:j + 1] = [cur[j - 1] + cur[j]]
                    j -= 1
                    nova.add(tuple(cur))
        stanja = nova
        if any(len(st) == 1 for st in stanja):
            break
    print("Yes" if any(len(st) == 1 for st in stanja) else "No")

main()
