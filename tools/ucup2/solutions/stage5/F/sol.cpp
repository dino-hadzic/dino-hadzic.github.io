// 2nd Universal Cup, Stage 5: Northern – F "Forever Young"
// Broj šetnji duljine k po Youngovoj rešetki od dijagrama A do dijagrama B.
// Ideja: svaku šetnju svodimo na šetnje oblika "prvo samo brisanje ćelija, zatim samo dodavanje"
// pomoću pravila  (dodaj, obriši) = (obriši, dodaj) + (ništa).  Rezultat:
//   odgovor = sum_d  k! / (2^j * j! * d! * u!) * G(d),   u = d + |B| - |A|,  j = (k - d - u) / 2,
// gdje je G(d) = sum po dijagramima C (|C| = |A| - d, C u A i u B) od
//   (broj načina da se A brisanjem ćelija svede na C) * (isto za B).
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 998244353;

long long power(long long a, long long e) {
    long long r = 1;
    a %= MOD;
    while (e > 0) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}

// Dijagram pamtimo kao string duljina redaka (nerastuće, bez nula na kraju).
typedef unordered_map<string, long long> Layer;

// layers[t] = svi dijagrami koji nastaju iz početnog brisanjem t ćelija,
// zajedno s brojem redoslijeda brisanja koji do njih vode (mod MOD).
vector<Layer> removalWays(const string& start) {
    int size = 0;
    for (char c : start) size += c;
    vector<Layer> layers(size + 1);
    layers[0][start] = 1;
    for (int t = 0; t < size; t++) {
        for (const auto& [shape, ways] : layers[t]) {
            int rows = shape.size();
            for (int i = 0; i < rows; i++) {
                // ćelija na kraju retka i smije se obrisati ako je idući redak strogo kraći
                if (i + 1 < rows && shape[i + 1] == shape[i]) continue;
                string next = shape;
                next[i]--;
                if (next[i] == 0) next.pop_back(); // to može biti samo zadnji redak
                long long& slot = layers[t + 1][next];
                slot = (slot + ways) % MOD;
            }
        }
    }
    return layers;
}

string readDiagram() {
    int n;
    scanf("%d", &n);
    string s(n, 0);
    for (int i = 0; i < n; i++) {
        int x;
        scanf("%d", &x);
        s[i] = (char)x;
    }
    return s;
}

int main() {
    string A = readDiagram();
    string B = readDiagram();
    int k;
    scanf("%d", &k);

    vector<Layer> fromA = removalWays(A), fromB = removalWays(B);
    int sizeA = fromA.size() - 1, sizeB = fromB.size() - 1;

    // faktorijeli i inverzi do k
    vector<long long> fact(k + 1), inv(k + 1);
    fact[0] = 1;
    for (int i = 1; i <= k; i++) fact[i] = fact[i - 1] * i % MOD;
    inv[k] = power(fact[k], MOD - 2);
    for (int i = k; i > 0; i--) inv[i - 1] = inv[i] * i % MOD;
    const long long half = (MOD + 1) / 2;

    long long answer = 0;
    for (int d = 0; d <= sizeA; d++) {
        int u = d + sizeB - sizeA; // broj dodavanja nakon d brisanja
        if (u < 0 || u > sizeB) continue;
        int rest = k - d - u; // koraci koji se "pokrate" u parovima
        if (rest < 0 || rest % 2 != 0) continue;
        int j = rest / 2;

        // G(d): zajednički poddijagrami s |A| - d ćelija (iz B je obrisano u ćelija)
        const Layer& la = fromA[d];
        const Layer& lb = fromB[u];
        long long G = 0;
        for (const auto& [shape, ways] : la) {
            auto it = lb.find(shape);
            if (it != lb.end()) G = (G + ways * it->second) % MOD;
        }
        if (G == 0) continue;

        long long coef = fact[k] * inv[j] % MOD * inv[d] % MOD * inv[u] % MOD * power(half, j) % MOD;
        answer = (answer + coef * G) % MOD;
    }
    printf("%lld\n", answer);
    return 0;
}
