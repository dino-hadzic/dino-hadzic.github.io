// 2nd Universal Cup, Stage 2: SPb - K "Poor Students"
// Min-cost max-flow uzastopnim najkraćim putovima, ali se najkraći put traži
// u malom grafu na k kolegija umjesto u grafu s n studenata.
// Složenost: O(n k^3 + n k^2 log n).
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
typedef pair<ll, int> Zapis;                       // (cijena, student)
typedef priority_queue<Zapis, vector<Zapis>, greater<Zapis>> Hrpa;

const ll INF = LLONG_MAX / 4;
const int K = 10;

int n, k;
vector<array<int, K>> c;      // c[i][j] = frustracija studenta i na kolegiju j
vector<int> gdje;             // gdje[i] = kolegij studenta i, ili -1 ako još nije raspoređen
int kap[K], br[K];            // kapacitet kolegija i trenutačni broj studenata na njemu

Hrpa novi[K];                 // novi[j]: neraspoređeni studenti po cijeni c[i][j]
Hrpa prijelaz[K][K];          // prijelaz[j][x]: studenti s kolegija j po cijeni c[i][x] - c[i][j]

// Student s upravo je došao na kolegij j: ubaci ga u hrpe svih prijelaza s j.
void upisi(int s, int j) {
    gdje[s] = j;
    for (int x = 0; x < k; x++)
        if (x != j) prijelaz[j][x].push({(ll)c[s][x] - c[s][j], s});
}

int main() {
    if (scanf("%d %d", &n, &k) != 2) return 0;
    c.resize(n);
    gdje.assign(n, -1);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < k; j++) {
            scanf("%d", &c[i][j]);
            novi[j].push({c[i][j], i});
        }
    for (int j = 0; j < k; j++) scanf("%d", &kap[j]);

    ll odgovor = 0;
    for (int korak = 0; korak < n; korak++) {
        ll d[K];              // d[j] = najkraća udaljenost od izvora do kolegija j
        int rod[K];           // rod[j] = prethodni kolegij na putu, -1 = ravno iz izvora
        int prvi[K];          // prvi[j] = najbolji novi student za kolegij j
        ll w[K][K];           // w[j][x] = cijena najboljeg prijelaza j -> x
        int tko[K][K];        // tko[j][x] = student koji ostvaruje w[j][x]

        // Lijeno brisanje: s vrha hrpe mičemo zapise koji više ne vrijede.
        for (int j = 0; j < k; j++) {
            Hrpa &h = novi[j];
            while (gdje[h.top().second] != -1) h.pop();   // neraspoređeni student uvijek postoji
            d[j] = h.top().first;
            prvi[j] = h.top().second;
            rod[j] = -1;
        }
        for (int j = 0; j < k; j++)
            for (int x = 0; x < k; x++) {
                w[j][x] = INF;
                tko[j][x] = -1;
                if (j == x) continue;
                Hrpa &h = prijelaz[j][x];
                while (!h.empty() && gdje[h.top().second] != j) h.pop();
                if (!h.empty()) {
                    w[j][x] = h.top().first;
                    tko[j][x] = h.top().second;
                }
            }

        // Bellman-Ford na grafu kolegija (negativnih ciklusa nema).
        for (int runda = 0; runda < k - 1; runda++) {
            bool promjena = false;
            for (int j = 0; j < k; j++)
                for (int x = 0; x < k; x++)
                    if (w[j][x] != INF && d[j] + w[j][x] < d[x]) {
                        d[x] = d[j] + w[j][x];
                        rod[x] = j;
                        promjena = true;
                    }
            if (!promjena) break;
        }

        // Kraj puta: najbliži kolegij na kojem još ima mjesta.
        int t = -1;
        for (int j = 0; j < k; j++)
            if (br[j] < kap[j] && (t == -1 || d[j] < d[t])) t = j;
        odgovor += d[t];
        br[t]++;

        // Provedi put unatrag: po jedan student seli se s rod[v] na v.
        int v = t;
        while (rod[v] != -1) {
            int u = rod[v];
            upisi(tko[u][v], v);
            v = u;
        }
        upisi(prvi[v], v);    // novi student dolazi na prvi kolegij puta
    }
    printf("%lld\n", odgovor);
    return 0;
}
