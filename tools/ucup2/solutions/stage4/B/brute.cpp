// Brute force za mali n: isproba sva bojenja i sve skupove tetiva izravno po definiciji.
#include <bits/stdc++.h>
using namespace std;

int n;
string s;
int luk[10], tocka[10], par_[10];

// Tetive ne smiju se sjeći; dva luka različitih boja moraju biti razdvojena nekom tetivom.
bool provjeri() {
    vector<pair<int, int>> t;
    for (int i = 0; i < n; i++)
        if (par_[i] > i) t.push_back({i, par_[i]});
    for (auto a : t)
        for (auto b : t)
            if (a.first < b.first && b.first < a.second && a.second < b.second) return false;
    // Točka i leži između luka i i luka i+1; tetiva (u, v), u < v, odvaja lukove u+1..v od ostalih.
    for (int x = 0; x < n; x++)
        for (int y = x + 1; y < n; y++) {
            if (luk[x] == luk[y]) continue;
            bool razdvojeni = false;
            for (auto c : t) {
                bool ux = (c.first < x && x <= c.second), uy = (c.first < y && y <= c.second);
                if (ux != uy) razdvojeni = true;
            }
            if (!razdvojeni) return false;
        }
    return true;
}

// Sva (djelomična) sparivanja točaka iste boje.
bool sparuj(int i) {
    if (i == n) return provjeri();
    if (par_[i] != -1) return sparuj(i + 1);
    if (sparuj(i + 1)) return true;
    for (int j = i + 1; j < n; j++)
        if (par_[j] == -1 && tocka[j] == tocka[i]) {
            par_[i] = j; par_[j] = i;
            bool ok = sparuj(i + 1);
            par_[i] = par_[j] = -1;
            if (ok) return true;
        }
    return false;
}

int main() {
    cin >> n >> s;
    long long odgovor = 0;
    for (int ml = 0; ml < (1 << n); ml++)
        for (int mt = 0; mt < (1 << n); mt++) {
            bool ok = true;
            for (int i = 0; i < n && ok; i++) {
                luk[i] = ml >> i & 1; tocka[i] = mt >> i & 1;
                char a = s[2 * i], b = s[2 * i + 1];
                if (a != '?' && a != "YP"[luk[i]]) ok = false;
                if (b != '?' && b != "RB"[tocka[i]]) ok = false;
                par_[i] = -1;
            }
            if (ok && sparuj(0)) odgovor++;
        }
    printf("%lld\n", odgovor % 998244353);
}
