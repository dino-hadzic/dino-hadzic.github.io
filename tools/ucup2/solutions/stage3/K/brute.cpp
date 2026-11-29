// Brute force: nakon svake operacije izravno izračunaj max(a_i + b_i) u O(n).
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, q;
    scanf("%d %d", &n, &q);
    vector<long long> a(n);
    deque<long long> b(n);
    for (auto &x : a) scanf("%lld", &x);
    for (auto &x : b) scanf("%lld", &x);
    auto f = [&]() {
        long long naj = 0;
        for (int i = 0; i < n; i++) naj = max(naj, a[i] + b[i]);
        return naj;
    };
    long long zadnji = f();
    printf("%lld\n", zadnji);
    while (q--) {
        long long v;
        scanf("%lld", &v);
        v ^= zadnji;
        b.pop_front();
        b.push_back(v);
        zadnji = f();
        printf("%lld\n", zadnji);
    }
    return 0;
}
