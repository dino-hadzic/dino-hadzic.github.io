// 2nd Universal Cup, Stage 2: SPb – A "Mixed Messages"
// Biramo podniz "spbsu"; svako neodabrano slovo koje ostane unutar njega
// košta onoliko zamjena koliko slova kodne riječi mora preskočiti do bližeg ruba:
// 1, 2, 2, 1 za četiri razmaka. Minimum nalazimo dinamikom po prefiksu.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    string s;
    if (!(cin >> n >> s)) return 0;

    const string rijec = "spbsu";
    const int K = 5;
    // cijena[k] = cijena preskakanja jednog slova dok je odabrano točno k slova riječi
    const long long cijena[K + 1] = {0, 1, 2, 2, 1, 0};
    const long long INF = LLONG_MAX / 4;

    // dp[k] = najmanja cijena za obrađeni prefiks ako je odabrano prvih k slova riječi
    array<long long, K + 1> dp;
    dp.fill(INF);
    dp[0] = 0;

    for (char c : s) {
        array<long long, K + 1> novi;
        novi.fill(INF);
        for (int k = 0; k <= K; k++) {
            if (dp[k] >= INF) continue;
            // slovo c ne odabiremo: plaćamo cijenu razmaka u kojem se nalazi
            novi[k] = min(novi[k], dp[k] + cijena[k]);
            // slovo c odabiremo kao (k+1)-vo slovo kodne riječi
            if (k < K && c == rijec[k]) novi[k + 1] = min(novi[k + 1], dp[k]);
        }
        dp = novi;
    }

    cout << dp[K] << "\n";
    return 0;
}
