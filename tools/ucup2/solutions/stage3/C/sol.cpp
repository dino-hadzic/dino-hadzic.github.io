// Clique Challenge (2nd Universal Cup, Stage 3: Binjiang, zadatak C)
// Broj nepraznih klika u grafu s n, m <= 1000, modulo 1e9+7.
//
// Ideja: vrhove poredamo po stupnju (uzlazno). Svaku kliku brojimo kod njezina
// prvog vrha x u tom poretku; ostali vrhovi klike su tada "desni" susjedi od x,
// a njih je najviše sqrt(2m) <= 44. Broj klika u grafu s k <= 44 vrhova računamo
// tehnikom "meet in the middle" u O(2^(k/2)).
#include <bits/stdc++.h>
using namespace std;

typedef unsigned long long u64;
typedef unsigned int u32;
const u64 MOD = 1000000007ULL;
const u32 NIJE_KLIKA = 0xFFFFFFFFu; // oznaka: podskup lijeve polovice nije klika

int main() {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    vector<vector<int>> susjedi(n);
    vector<vector<char>> brid(n, vector<char>(n, 0));
    for (int i = 0; i < m; i++) {
        int u, v;
        scanf("%d %d", &u, &v);
        u--; v--;
        susjedi[u].push_back(v);
        susjedi[v].push_back(u);
        brid[u][v] = brid[v][u] = 1;
    }

    // poredak po (stupanj, oznaka); mjesto[v] = pozicija vrha v u poretku
    vector<int> red(n), mjesto(n);
    iota(red.begin(), red.end(), 0);
    sort(red.begin(), red.end(), [&](int a, int b) {
        if (susjedi[a].size() != susjedi[b].size()) return susjedi[a].size() < susjedi[b].size();
        return a < b;
    });
    for (int i = 0; i < n; i++) mjesto[red[i]] = i;

    // desni susjedi svakog vrha i najveći broj desnih susjeda
    vector<vector<int>> desni(n);
    int najvise = 0;
    for (int x = 0; x < n; x++) {
        for (int y : susjedi[x])
            if (mjesto[y] > mjesto[x]) desni[x].push_back(y);
        najvise = max(najvise, (int)desni[x].size());
    }

    // polovice imaju najviše ceil(najvise / 2) vrhova
    int polovica = (najvise + 1) / 2;
    vector<u32> klikaB((size_t)1 << polovica); // klikaB[T] = broj klika unutar skupa T desne polovice (s praznom)
    vector<u32> zajB((size_t)1 << polovica);   // zajB[S] = zajednički susjedi u B klike S iz lijeve polovice

    u64 odgovor = 0;
    for (int x = 0; x < n; x++) {
        const vector<int>& L = desni[x];
        int k = L.size();
        int ka = k / 2, kb = k - ka; // A = L[0..ka-1], B = L[ka..k-1]

        // maske susjedstva unutar A, unutar B te iz A prema B
        vector<u32> aa(ka, 0), ab(ka, 0), bb(kb, 0);
        for (int i = 0; i < ka; i++) {
            for (int j = 0; j < ka; j++)
                if (brid[L[i]][L[j]]) aa[i] |= 1u << j;
            for (int j = 0; j < kb; j++)
                if (brid[L[i]][L[ka + j]]) ab[i] |= 1u << j;
        }
        for (int i = 0; i < kb; i++)
            for (int j = 0; j < kb; j++)
                if (brid[L[ka + i]][L[ka + j]]) bb[i] |= 1u << j;

        // klikaB[T]: najmanji vrh v iz T ili nije u kliki (T \ {v}) ili jest (ostatak mora biti u N(v))
        klikaB[0] = 1;
        for (u32 T = 1; T < (1u << kb); T++) {
            int v = __builtin_ctz(T);
            u32 ostatak = T & (T - 1);
            klikaB[T] = klikaB[ostatak] + klikaB[ostatak & bb[v]];
        }

        // sve klike S iz A: svakoj pribrojimo broj klika u njezinim zajedničkim susjedima iz B
        u64 ukupno = 0;
        zajB[0] = (kb == 32 ? 0xFFFFFFFFu : (1u << kb) - 1);
        ukupno += klikaB[zajB[0]];
        for (u32 S = 1; S < (1u << ka); S++) {
            int v = __builtin_ctz(S);
            u32 ostatak = S & (S - 1);
            if (zajB[ostatak] == NIJE_KLIKA || (ostatak & ~aa[v]) != 0) {
                zajB[S] = NIJE_KLIKA;
            } else {
                zajB[S] = zajB[ostatak] & ab[v];
                ukupno += klikaB[zajB[S]];
            }
        }
        // ukupno = broj klika (s praznom) među desnim susjedima od x
        //        = broj klika grafa kojima je x prvi vrh u poretku
        odgovor = (odgovor + ukupno % MOD) % MOD;
    }
    printf("%llu\n", odgovor);
    return 0;
}
