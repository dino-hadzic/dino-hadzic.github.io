// 2nd Universal Cup, Stage 3: Binjiang - I. Monster Generator
// Pohlepni poredak za fiksni dan + O(n^2) trenutaka u kojima se poredak moze promijeniti;
// izmedju dvaju takvih trenutaka potreban HP je maksimum n+1 pravaca, pa ga zbrajamo
// po dijelovima gornje ovojnice (konveksne ljuske pravaca). Slozenost O(n^3 log n).
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
typedef unsigned long long ull;
typedef __int128 lll;
typedef unsigned __int128 ulll;

int n;
ull m;
ll a[105], da[105], b[105], db[105];
lll curA[105], curB[105];   // vrijednosti a_i, b_i na pocetku trenutnog odsjecka
vector<ull> cuts;           // dani u kojima pocinje novi odsjecak

// Pravac c + d*t (c, d su razlike ulaznih brojeva). Ako mijenja predznak u t0 >= 0,
// novi odsjecak mora poceti u ceil(t0) i u floor(t0) + 1.
void addCrossing(ll c, ll d) {
    if (d == 0 || c == 0) {
        // d == 0: predznak je stalan; c == 0: nultocka je t0 = 0, odsjecak pocinje u 1
        if (d != 0 && m >= 1) cuts.push_back(1);
        return;
    }
    if ((c > 0) == (d > 0)) return;          // nultocka je negativna
    ull p = c > 0 ? (ull)c : (ull)(-c);
    ull q = d > 0 ? (ull)d : (ull)(-d);
    ull fl = p / q;                           // floor(t0), najvise 10^15
    ull ce = fl + (p % q != 0);
    if (ce >= 1 && ce <= m) cuts.push_back(ce);
    if (fl + 1 <= m) cuts.push_back(fl + 1);
}

// Pohlepni poredak: najprije cudovista s a <= b po rastucem a, zatim ostala po padajucem b.
bool before(int i, int j) {
    bool gi = curA[i] <= curB[i], gj = curA[j] <= curB[j];
    if (gi != gj) return gi;
    if (gi) return curA[i] < curA[j];
    return curB[i] > curB[j];
}

struct Line { ll k, c; };   // y = k*x + c; |k|, |c| <= 10^17

// floor(p / q) za q > 0
ll floorDiv(ll p, ll q) {
    ll r = p / q;
    if (p % q != 0 && p < 0) r--;
    return r;
}

// Zbroj (k*x + c) po cijelim x iz [l, r], modulo 2^64.
ull sumLine(const Line &f, ull l, ull r) {
    ulll cnt = (ulll)(r - l) + 1;
    ulll sx = ((ulll)l + r) * cnt / 2;        // l + (l+1) + ... + r, najvise ~10^36
    return (ull)f.k * (ull)sx + (ull)f.c * (ull)cnt;
}

int main() {
    scanf("%d %llu", &n, &m);
    for (int i = 0; i < n; i++) scanf("%lld %lld %lld %lld", &a[i], &da[i], &b[i], &db[i]);

    // 1) Trenuci u kojima se moze promijeniti ishod neke usporedbe.
    cuts.push_back(0);
    for (int i = 0; i < n; i++) {
        addCrossing(a[i] - b[i], da[i] - db[i]);                 // a_i = b_i
        for (int j = i + 1; j < n; j++) {
            addCrossing(a[i] - a[j], da[i] - da[j]);             // a_i = a_j
            addCrossing(b[i] - b[j], db[i] - db[j]);             // b_i = b_j
        }
    }
    sort(cuts.begin(), cuts.end());
    cuts.erase(unique(cuts.begin(), cuts.end()), cuts.end());

    vector<int> ord(n);
    for (int i = 0; i < n; i++) ord[i] = i;
    vector<Line> lines, hull;
    ull answer = 0;

    for (size_t s = 0; s < cuts.size(); s++) {
        ull L = cuts[s];
        ull R = s + 1 < cuts.size() ? cuts[s + 1] - 1 : m;       // odsjecak dana [L, R]

        // 2) Pohlepni poredak za dan L vrijedi na cijelom odsjecku. Poredak se izmedju
        //    susjednih odsjecaka malo mijenja, pa je sortiranje umetanjem brzo.
        for (int i = 0; i < n; i++) {
            curA[i] = (lll)a[i] + (lll)da[i] * L;
            curB[i] = (lll)b[i] + (lll)db[i] * L;
        }
        for (int i = 1; i < n; i++) {
            int x = ord[i], j = i;
            while (j > 0 && before(x, ord[j - 1])) { ord[j] = ord[j - 1]; j--; }
            ord[j] = x;
        }

        // 3) Pravci: 0 i (zbroj prvih i a-ova) - (zbroj prvih i-1 b-ova) kao funkcije dana.
        lines.clear();
        lines.push_back({0, 0});
        ll k = 0, c = 0;
        for (int i = 0; i < n; i++) {
            int x = ord[i];
            lines.push_back({k + da[x], c + a[x]});
            k += da[x] - db[x];
            c += a[x] - b[x];
        }

        // 4) Gornja ovojnica: pravci po rastucem nagibu, monotoni stog.
        sort(lines.begin(), lines.end(), [](const Line &p, const Line &q) {
            return p.k != q.k ? p.k < q.k : p.c < q.c;
        });
        hull.clear();
        for (const Line &f : lines) {
            if (!hull.empty() && hull.back().k == f.k) hull.pop_back();   // isti nagib: ostaje veci c
            while (hull.size() >= 2) {
                const Line &f1 = hull[hull.size() - 2], &f2 = hull.back();
                // f2 je suvisan ako sjeciste (f1, f2) nije lijevo od sjecista (f2, f)
                if ((lll)(f1.c - f2.c) * (f.k - f2.k) >= (lll)(f2.c - f.c) * (f2.k - f1.k)) hull.pop_back();
                else break;
            }
            hull.push_back(f);
        }

        // 5) Zbroj maksimuma po cijelim danima iz [L, R], dio po dio ovojnice.
        ull cur = L;
        bool done = false;
        for (size_t i = 0; i < hull.size() && !done; i++) {
            ull end;                          // zadnji dan na kojem je hull[i] >= hull[i+1]
            if (i + 1 == hull.size()) end = R;
            else {
                ll t = floorDiv(hull[i].c - hull[i + 1].c, hull[i + 1].k - hull[i].k);
                if (t < 0 || (ull)t < cur) continue;
                end = min((ull)t, R);
            }
            answer += sumLine(hull[i], cur, end);
            if (end == R) done = true;
            else cur = end + 1;
        }
    }
    printf("%llu\n", answer);
    return 0;
}
