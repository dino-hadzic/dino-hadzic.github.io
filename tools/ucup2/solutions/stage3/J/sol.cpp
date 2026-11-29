// 2nd Universal Cup, Stage 3: Binjiang - J "Find the Gap"
// Normala optimalnog para ravnina je vektorski produkt dvaju nekolinearnih
// vektora oblika P_j - P_i. Isprobamo sve takve parove vektora: O(n^5).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

struct Vec {
    ll x, y, z;
};

static Vec razlika(const Vec& a, const Vec& b) { return {a.x - b.x, a.y - b.y, a.z - b.z}; }

static Vec vektorski(const Vec& a, const Vec& b) {
    return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x};
}

static ll skalarni(const Vec& a, const Vec& b) { return a.x * b.x + a.y * b.y + a.z * b.z; }

int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<Vec> p(n);
    for (auto& q : p) scanf("%lld %lld %lld", &q.x, &q.y, &q.z);

    // svi vektori izmedu parova tocaka (dovoljan je jedan smjer po paru)
    vector<Vec> v;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) v.push_back(razlika(p[j], p[i]));

    // Ako ne postoji nijedan par nekolinearnih vektora, sve su tocke na jednom
    // pravcu (ili je n <= 2) i odgovor je 0.
    bool imaKandidata = false;
    long double najbolje = 0;

    int m = v.size();
    for (int a = 0; a < m; a++) {
        for (int b = a + 1; b < m; b++) {
            Vec c = vektorski(v[a], v[b]);  // komponente do 2e8 po apsolutnoj vrijednosti
            if (c.x == 0 && c.y == 0 && c.z == 0) continue;  // kolinearni vektori

            // projekcije svih tocaka na normalu c (do 6e12, stane u long long)
            ll mn = LLONG_MAX, mx = LLONG_MIN;
            for (int i = 0; i < n; i++) {
                ll t = skalarni(c, p[i]);
                mn = min(mn, t);
                mx = max(mx, t);
            }

            // sirina procjepa = (max - min) / |c|; |c|^2 <= 1.2e17 je tocan cijeli broj
            long double sirina = (long double)(mx - mn) / sqrtl((long double)skalarni(c, c));
            if (!imaKandidata || sirina < najbolje) {
                imaKandidata = true;
                najbolje = sirina;
            }
        }
    }

    printf("%.15Lf\n", najbolje);
    return 0;
}
