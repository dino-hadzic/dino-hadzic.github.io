// Two Missing Numbers (2nd Universal Cup, Stage 5: Northern, zadatak D)
// Brojeve promatramo kao elemente polja GF(2^64). Stanje toka su dvije vrijednosti:
//   s1 = zbroj svih elemenata (= XOR),  s3 = zbroj kubova svih elemenata.
// Parovi jednakih brojeva se krate, pa je na kraju s1 = x + y, s3 = x^3 + y^3 i
//   x*y = (s1^3 + s3) / s1.
// Zatim rješavamo kvadratnu jednadžbu X^2 + s1*X + x*y = 0 nad poljem.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;

// Množenje u GF(2^64) = GF(2)[t] / (t^64 + t^4 + t^3 + t + 1).
static inline u64 mul(u64 a, u64 b) {
    u64 r = 0;
    for (int i = 0; i < 64; i++) {
        r ^= a & (0 - (b & 1));                   // ako je bit od b postavljen, dodaj a
        b >>= 1;
        a = (a << 1) ^ (0x1BULL & (0 - (a >> 63))); // a *= t, uz redukciju t^64 = t^4+t^3+t+1
    }
    return r;
}

static u64 power(u64 a, u64 e) {
    u64 r = 1;
    while (e) {
        if (e & 1) r = mul(r, a);
        a = mul(a, a);
        e >>= 1;
    }
    return r;
}

// Inverz: a^(2^64 - 2), jer je a^(2^64 - 1) = 1 za a != 0.
static u64 inverse(u64 a) { return power(a, ~0ULL - 1); }

// Brzo čitanje ulaza (do 10^6 brojeva s po 20 znamenaka).
static char buf[1 << 16];
static size_t bufLen = 0, bufPos = 0;
static inline int readChar() {
    if (bufPos == bufLen) {
        bufLen = fread(buf, 1, sizeof(buf), stdin);
        bufPos = 0;
        if (bufLen == 0) return -1;
    }
    return buf[bufPos++];
}
static bool readU64(u64 &x) {
    int c = readChar();
    while (c != -1 && (c < '0' || c > '9')) c = readChar();
    if (c == -1) return false;
    x = 0;
    while (c >= '0' && c <= '9') {
        x = x * 10 + (u64)(c - '0');
        c = readChar();
    }
    return true;
}

// Polinom c1*X + c0 po modulu p(X) = X^2 + A*X + B.
struct Lin { u64 c1, c0; };
static u64 A, B;
static Lin mulMod(const Lin &p, const Lin &q) {
    u64 hi = mul(p.c1, q.c1);                       // koeficijent uz X^2; X^2 = A*X + B
    Lin r;
    r.c1 = mul(p.c1, q.c0) ^ mul(p.c0, q.c1) ^ mul(hi, A);
    r.c0 = mul(p.c0, q.c0) ^ mul(hi, B);
    return r;
}

int main() {
    u64 q, n, s1 = 0, s3 = 0;
    readU64(q);
    readU64(n);
    if (q == 2) {          // nastavljamo od stanja koje smo ispisali u prvom pokretanju
        readU64(s1);
        readU64(s3);
    }
    for (u64 i = 0; i < n; i++) {
        u64 z;
        readU64(z);
        s1 ^= z;
        s3 ^= mul(mul(z, z), z);
    }
    if (q == 1) {
        printf("%llu %llu\n", s1, s3);
        return 0;
    }

    // s1 = x + y != 0 (x i y su različiti), x*y = (s1^3 + s3) / s1.
    A = s1;
    B = mul(mul(mul(s1, s1), s1) ^ s3, inverse(s1));

    // Tražimo korijen od p(X) = X^2 + A*X + B: za slučajni r računamo
    // (X + r)^((2^64-1)/3) mod p(X) = u*X + v. Ako je točno jedan korijen w takav da je
    // (w + r)^((2^64-1)/3) = 1, onda je gcd(u*X + v + 1, p) = X + w, tj. w = (v + 1) / u.
    mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());
    const u64 E = 0x5555555555555555ULL;            // (2^64 - 1) / 3
    u64 root = 0;
    for (int iter = 0; iter < 1000; iter++) {
        u64 r = rng();
        Lin base = {1, r}, res = {0, 1};
        for (u64 e = E; e; e >>= 1) {
            if (e & 1) res = mulMod(res, base);
            base = mulMod(base, base);
        }
        if (res.c1 == 0) continue;                  // gcd je konstanta ili cijeli p: novi r
        u64 w = mul(res.c0 ^ 1, inverse(res.c1));
        if ((mul(w, w) ^ mul(A, w) ^ B) == 0) {     // provjera da je w zaista korijen
            root = w;
            break;
        }
    }
    printf("%llu %llu\n", root, root ^ A);          // drugi korijen je A + w
    return 0;
}
