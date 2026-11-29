// Brute force: izravni LCS DP nad stvarno ispisanim riječima A^n i B^m (samo za male ulaze).
#include <bits/stdc++.h>
using namespace std;
int main() {
    long long n, m;
    string A, B;
    cin >> n >> m >> A >> B;
    string a, b;
    for (long long i = 0; i < n; i++) a += A;
    for (long long i = 0; i < m; i++) b += B;
    vector<int> prv(b.size() + 1, 0), cur(b.size() + 1, 0);
    for (size_t i = 0; i < a.size(); i++) {
        for (size_t j = 0; j < b.size(); j++)
            cur[j + 1] = (a[i] == b[j]) ? prv[j] + 1 : max(prv[j + 1], cur[j]);
        swap(prv, cur);
    }
    printf("%d\n", prv[b.size()]);
}
