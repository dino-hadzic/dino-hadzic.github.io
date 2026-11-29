// Lokalni sudac za H "Harumachi Kaze".
// Pokretanje:  interactor <test> <izlaz_s_odgovorima>   (stdin/stdout spojeni cijevima na rjesenje)
// Test: javni ulaz zadatka, a zatim opis skrivene permutacije p:
//   "key K"                      – pseudoslucajna bijekcija na 64 bita odredena kljucem K, ili
//   "map m x1 p(x1) ... xm p(xm)" – eksplicitna tablica (za sluzbeni primjer; p(0) = 0 se podrazumijeva,
//                                   poziv koji izade iz tablice prijavljuje se kao greska testa).
// Provjerava: broj poziva <= 1.6e6, nema zbroja >= 2^64, tocnost svih odgovora.
// Na stderr ispisuje "OK calls=..." ili "WA ...".
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;

static u64 M1, M2, I1, I2; static bool ident = true;
static u64 mix(u64 z) { z += 0x9E3779B97F4A7C15ULL; z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL; z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL; return z ^ (z >> 31); }
static u64 inv(u64 a) { u64 x = a; for (int i = 0; i < 6; i++) x *= 2 - a * x; return x; }
static void setKey(u64 k) { ident = (k == 0); if (ident) return; M1 = mix(k) | 1; M2 = mix(k + 1) | 1; I1 = inv(M1); I2 = inv(M2); }
static bool useMap = false; static map<u64, u64> fw, bw;
static void fail(const string& s) { fprintf(stderr, "WA %s\n", s.c_str()); exit(1); }
static u64 p(u64 x) { if (useMap) { if (!fw.count(x)) fail("kod izvan tablice"); return fw[x]; } if (ident) return x; u64 y = x * M1; y ^= y >> 31; y *= M2; y ^= y >> 29; return y; }
static u64 pinv(u64 y) { if (useMap) { if (!bw.count(y)) fail("vrijednost izvan tablice"); return bw[y]; } if (ident) return y; y ^= (y >> 29) ^ (y >> 58); y *= I2; y ^= (y >> 31) ^ (y >> 62); y *= I1; return y; }

int main(int argc, char** argv) {
    FILE* f = fopen(argv[1], "r");
    int n, q, B;
    fscanf(f, "%d %d %d", &n, &q, &B);
    vector<u64> a(n), b(n);
    for (auto& x : a) fscanf(f, "%llu", &x);
    for (auto& x : b) fscanf(f, "%llu", &x);
    struct Q { int type, t, pos; u64 x; int k; };
    vector<Q> qs(q);
    for (auto& e : qs) {
        fscanf(f, "%d", &e.type);
        if (e.type == 1) fscanf(f, "%d %d %llu", &e.t, &e.pos, &e.x); else fscanf(f, "%d", &e.k);
    }
    char word[16]; u64 key = 0;
    if (fscanf(f, "%15s %llu", word, &key) == 2) {
        if (string(word) == "map") {
            useMap = true; fw[0] = 0; bw[0] = 0;
            for (u64 i = 0; i < key; i++) { u64 x, v; fscanf(f, "%llu %llu", &x, &v); fw[x] = v; bw[v] = x; }
        } else setKey(key);
    }
    fclose(f);

    // javni ulaz
    printf("%d %d %d\n", n, q, B);
    for (int i = 0; i < n; i++) printf("%llu%c", a[i], i + 1 < n ? ' ' : '\n');
    for (int i = 0; i < n; i++) printf("%llu%c", b[i], i + 1 < n ? ' ' : '\n');
    for (auto& e : qs) { if (e.type == 1) printf("1 %d %d %llu\n", e.t, e.pos, e.x); else printf("2 %d\n", e.k); }
    fflush(stdout);

    // pozivi
    long long calls = 0; int m = -1;
    while (true) {
        char t[8];
        if (scanf("%7s", t) != 1) fail("neocekivan kraj izlaza");
        if (t[0] == '!') { if (scanf("%d", &m) != 1) fail("nema m"); break; }
        u64 x, y;
        if (scanf("%llu %llu", &x, &y) != 2) fail("los poziv");
        if (++calls > 1600000) fail("previse poziva");
        if (t[0] == 'A') {
            unsigned __int128 s = (unsigned __int128)p(x) + p(y);
            if (s >> 64) fail("zbroj >= 2^64");
            printf("%llu\n", pinv((u64)s));
        } else if (t[0] == 'C') {
            printf("%llu\n", pinv(min(p(x), p(y))));
        } else fail("nepoznat poziv");
        fflush(stdout);
    }
    vector<u64> got(max(m, 0));
    for (auto& x : got) if (scanf("%llu", &x) != 1) fail("premalo odgovora");

    // tocni odgovori (izravno, s poznatom permutacijom)
    vector<u64> exp, va(n), vb(n), c(2 * n);
    for (int i = 0; i < n; i++) { va[i] = p(a[i]); vb[i] = p(b[i]); }
    for (auto& e : qs) {
        if (e.type == 1) { (e.t == 1 ? va : vb)[e.pos - 1] = p(e.x); continue; }
        u64 s = 0; for (int i = 0; i < n; i++) { s += va[i]; c[i] = s; }
        s = 0; for (int i = 0; i < n; i++) { s += vb[i]; c[n + i] = s; }
        nth_element(c.begin(), c.begin() + (e.k - 1), c.end());
        exp.push_back(pinv(c[e.k - 1]));
    }
    FILE* o = fopen(argv[2], "w");
    for (auto x : got) fprintf(o, "%llu ", x);
    fprintf(o, "\n"); fclose(o);
    if ((int)exp.size() != m) fail("krivi m");
    for (int i = 0; i < m; i++) if (exp[i] != got[i]) fail("krivi odgovor na upit " + to_string(i + 1));
    fprintf(stderr, "OK calls=%lld\n", calls);
    return 0;
}
