// 2nd Universal Cup, Stage 5: Northern – G "Good and Lucky Matrices"
// Bijekcija dobre matrice <-> sretne matrice: Gaussova eliminacija bez zamjene redaka,
// pri čemu se u odgovor "zamrzavaju" vrijednosti prije nego ih eliminacija promijeni.
// Složenost O(n^3 / 64) s bitovnim recima.
#include <bits/stdc++.h>
using namespace std;

typedef unsigned long long ull;
typedef vector<ull> Row;

static int n, W;              // veličina matrice i broj 64-bitnih riječi po retku

static inline bool getBit(const Row &r, int c) { return (r[c >> 6] >> (c & 63)) & 1ULL; }
static inline void setBit(Row &r, int c) { r[c >> 6] |= 1ULL << (c & 63); }
static inline void clearBit(Row &r, int c) { r[c >> 6] &= ~(1ULL << (c & 63)); }

// Prvi (najljeviji) stupac u kojem redak ima jedinicu među još neiskorištenim stupcima; -1 ako ga nema.
static int firstFree(const Row &r, const Row &unusedCols) {
    for (int w = 0; w < W; w++) {
        ull x = r[w] & unusedCols[w];
        if (x) return w * 64 + __builtin_ctzll(x);
    }
    return -1;
}

static inline void xorInto(Row &a, const Row &b) {
    for (int w = 0; w < W; w++) a[w] ^= b[w];
}

// dobra -> sretna. Vraća false ako ulaz nije regularna matrica (ne bi se smjelo dogoditi).
static bool goodToLucky(vector<Row> &A, vector<Row> &B) {
    Row unusedCols(W, 0);
    for (int c = 0; c < n; c++) setBit(unusedCols, c);
    B.assign(n, Row(W, 0));
    for (int i = 0; i < n; i++) {
        int j = firstFree(A[i], unusedCols);
        if (j < 0) return false;
        // zamrzni redak i na neiskorištenim stupcima (iskorišteni su zamrznuti ranije)
        for (int w = 0; w < W; w++) B[i][w] |= A[i][w] & unusedCols[w];
        // zamrzni stupac j ispod retka i, pa tek onda eliminiraj
        for (int r = i + 1; r < n; r++) {
            if (getBit(A[r], j)) {
                setBit(B[r], j);
                xorInto(A[r], A[i]);
            }
        }
        clearBit(unusedCols, j);
    }
    return true;
}

// sretna -> dobra. Vraća false ako pohlepno sparivanje ne uspije (ne bi se smjelo dogoditi).
static bool luckyToGood(const vector<Row> &B, vector<Row> &A) {
    Row unusedCols(W, 0);
    for (int c = 0; c < n; c++) setBit(unusedCols, c);
    vector<int> match(n);
    A.assign(n, Row(W, 0));
    // završna matrica eliminacije: redak i = B[i] na stupcima slobodnim u trenutku i, inače 0
    for (int i = 0; i < n; i++) {
        int j = firstFree(B[i], unusedCols);
        if (j < 0) return false;
        match[i] = j;
        for (int w = 0; w < W; w++) A[i][w] = B[i][w] & unusedCols[w];
        clearBit(unusedCols, j);
    }
    // poništi korake eliminacije od zadnjeg prema prvom
    for (int i = n - 1; i >= 0; i--) {
        int j = match[i];
        for (int r = i + 1; r < n; r++)
            if (getBit(B[r], j)) xorInto(A[r], A[i]);
    }
    return true;
}

int main() {
    int t;
    if (scanf("%d", &t) != 1) return 0;
    static char type[16];
    string out;
    while (t--) {
        scanf("%15s %d", type, &n);
        W = (n + 63) / 64;
        vector<Row> M(n, Row(W, 0)), R;
        vector<char> buf(n + 2);
        for (int i = 0; i < n; i++) {
            scanf("%s", buf.data());
            for (int c = 0; c < n; c++)
                if (buf[c] == '1') setBit(M[i], c);
        }
        bool ok = (type[0] == 'g') ? goodToLucky(M, R) : luckyToGood(M, R);
        if (!ok) { out += "-1\n"; continue; }
        out += to_string(n);
        out += '\n';
        for (int i = 0; i < n; i++) {
            for (int c = 0; c < n; c++) out += getBit(R[i], c) ? '1' : '0';
            out += '\n';
        }
    }
    fputs(out.c_str(), stdout);
    return 0;
}
