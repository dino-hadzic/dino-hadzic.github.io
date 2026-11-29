// 2nd Universal Cup, Stage 3: Binjiang – G "GCD of Pattern Matching"
// Za svako slovo c računamo f[c] = zbroj težina m^j mjesta na kojima c stoji.
// Broj koji odgovara pridruživanju slovo -> znamenka je  x = sum d[c] * f[c].
//  * m = 2: postoji samo jedno pridruživanje (prvo slovo -> 1, drugo -> 0).
//  * k < m: odgovor je gcd svih f[c] (neiskorištena znamenka je "slovo" s f = 0).
//  * k = m: odgovor je gcd(x0, f[u] - f[v] za susjedna slova u, v),
//           gdje je x0 bilo koji broj koji odgovara uzorku.
// Sve vrijednosti su manje od 16^16 = 2^64, pa računamo u unsigned long long.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;

int main() {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    char p[32];
    while (T--) {
        int m;
        scanf("%d %s", &m, p);
        int n = strlen(p);

        // f[c] za svako slovo; redoslijed slova po prvom pojavljivanju
        ull f[26];
        bool ima[26];
        memset(f, 0, sizeof f);
        memset(ima, 0, sizeof ima);
        int red[26], k = 0;       // red[0] je prvo slovo uzorka
        ull tezina = 1;           // m^j, najviše 16^15 < 2^64
        for (int i = n - 1; i >= 0; i--) {
            f[p[i] - 'a'] += tezina;
            if (i > 0) tezina *= m;
        }
        for (int i = 0; i < n; i++) {
            int c = p[i] - 'a';
            if (!ima[c]) { ima[c] = true; red[k++] = c; }
        }

        ull odg;
        if (m == 2) {
            // jedino pridruživanje: prvo slovo je 1, drugo (ako postoji) 0
            odg = f[red[0]];
        } else if (k < m) {
            // postoji neiskorištena znamenka: gcd svih f[c]
            odg = 0;
            for (int i = 0; i < k; i++) odg = __gcd(odg, f[red[i]]);
        } else {
            // k = m: početni broj x0 – prvo slovo dobije 1, drugo 0, ostala 2, 3, ...
            ull x0 = 0;
            for (int i = 0; i < k; i++) {
                ull znamenka = (i == 0) ? 1 : (i == 1) ? 0 : (ull)i;
                x0 += znamenka * f[red[i]];
            }
            odg = x0;
            for (int i = 0; i + 1 < k; i++) {
                ull a = f[red[i]], b = f[red[i + 1]];
                odg = __gcd(odg, a > b ? a - b : b - a);
            }
        }
        printf("%llu\n", odg);
    }
    return 0;
}
