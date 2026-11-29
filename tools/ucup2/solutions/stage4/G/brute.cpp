// Brute force: isprobamo sve redoslijede postavljanja upita (DFS po prefiksima).
// Za svaki prefiks pamtimo, po poziciji, interval slova koja su još moguća.
// Čim neki interval postane prazan, igra staje - brojimo taj prefiks pod njegovom duljinom.
#include <bits/stdc++.h>
using namespace std;

int n;
vector<string> upit, odg;
vector<long long> broj;   // broj[i] = broj igara koje stanu nakon i-tog poteza
vector<bool> iskoristen;
const long long MOD = 998244353;

void dfs(int dubina, array<int, 5> lo, array<int, 5> hi) {
    for (int i = 0; i < n; i++) {
        if (iskoristen[i]) continue;
        array<int, 5> nlo = lo, nhi = hi;
        bool moguce = true;
        for (int p = 0; p < 5; p++) {
            int c = upit[i][p] - 'A';
            if (odg[i][p] == '=') { nlo[p] = max(nlo[p], c); nhi[p] = min(nhi[p], c); }
            else if (odg[i][p] == '<') nhi[p] = min(nhi[p], c - 1);   // tajno slovo < slovo upita
            else nlo[p] = max(nlo[p], c + 1);                          // tajno slovo > slovo upita
            if (nlo[p] > nhi[p]) moguce = false;
        }
        if (!moguce) { broj[dubina + 1]++; continue; }
        iskoristen[i] = true;
        dfs(dubina + 1, nlo, nhi);
        iskoristen[i] = false;
    }
}

int main() {
    cin >> n;
    upit.resize(n); odg.resize(n);
    for (int i = 0; i < n; i++) cin >> upit[i] >> odg[i];
    broj.assign(n + 2, 0);
    iskoristen.assign(n, false);
    array<int, 5> lo, hi;
    lo.fill(0); hi.fill(25);
    dfs(0, lo, hi);
    for (int i = 1; i <= n; i++) printf("%lld%c", broj[i] % MOD, i == n ? '\n' : ' ');
}
