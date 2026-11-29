// UCup 2, Stage 4 (Taipei), J. Joining Cats
// Promatramo vjetrove unatrag (od zadnjeg prema prvom). Stanje je interval [l, r] mačaka
// koje još moraju biti spojene u jednu pomoću preostalih (ranijih) vjetrova; na početku je
// to [1, n]. Vjetar snage s može s lijevog ruba "odrezati" blok l..l'-1 ukupne težine <= s
// (taj blok on u stvarnosti dogura do već spojene skupine [l', r]) ili simetrično s desnog
// ruba. Manji interval je uvijek lakši, pa uvijek režemo najviše što možemo i za svaki l
// pamtimo samo najmanji dostižni r:  dp[l] = min r.  Odgovor je "Yes" čim interval padne
// na jednu mačku. Dva pokazivača daju sve prijelaze jednog vjetra u O(n); ukupno O(n*k).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    int n, k;
    if (scanf("%d %d", &n, &k) != 2) return 0;
    vector<ll> pref(n + 1, 0);           // pref[j] = w_1 + ... + w_j
    for (int i = 1; i <= n; ++i) {
        ll w;
        scanf("%lld", &w);
        pref[i] = pref[i - 1] + w;
    }
    vector<ll> s(k);
    for (int i = 0; i < k; ++i) scanf("%lld", &s[i]);

    if (n == 1) { puts("Yes"); return 0; }

    const int INF = INT_MAX;
    // dp[l] = najmanji r takav da je interval [l, r] dostižno stanje (INF ako nijedan nije)
    vector<int> dp(n + 2, INF), novi(n + 2, INF);
    vector<int> lijevo(n + 2), desno(n + 2);
    dp[1] = n;

    for (int t = k - 1; t >= 0; --t) {
        ll snaga = s[t];
        // lijevo[l] = najveći l' <= n takav da je w_l + ... + w_{l'-1} <= snaga
        for (int l = 1, p = 1; l <= n; ++l) {
            if (p < l) p = l;
            while (p < n && pref[p] - pref[l - 1] <= snaga) ++p;
            lijevo[l] = p;
        }
        // desno[r] = najmanji r' >= 1 takav da je w_{r'+1} + ... + w_r <= snaga
        for (int r = n, p = n; r >= 1; --r) {
            if (p > r) p = r;
            while (p > 1 && pref[r] - pref[p - 1] <= snaga) --p;
            desno[r] = p;
        }

        fill(novi.begin(), novi.end(), INF);
        for (int l = 1; l <= n; ++l) {
            int r = dp[l];
            if (r == INF) continue;
            // vjetar puše s lijeve strane: blok l..l'-1 odlazi, ostaje [l', r]
            int l2 = lijevo[l];
            if (l2 >= r) { puts("Yes"); return 0; }
            novi[l2] = min(novi[l2], r);
            // vjetar puše s desne strane: blok r'+1..r odlazi, ostaje [l, r']
            int r2 = desno[r];
            if (r2 <= l) { puts("Yes"); return 0; }
            novi[l] = min(novi[l], r2);
        }
        dp.swap(novi);
    }
    puts("No");
    return 0;
}
