// Brute force: Dijkstra po svim cjelobrojnim točkama pravokutnika [0, M] x [0, M]
// (M = najveća koordinata u ulazu). Između svake dvije točke može se hodati
// (euklidska udaljenost), a ako obje leže na istom plusu, i voziti se za cijenu t.
// Ne koristi nikakvu tvrdnju o obliku optimalnog puta. Ispisuje samo najmanju energiju.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, t, ax, ay, bx, by;
    scanf("%d %d %d %d %d %d", &n, &t, &ax, &ay, &bx, &by);
    vector<int> px(n), py(n);
    int M = max(max(ax, ay), max(bx, by));
    for (int i = 0; i < n; i++) {
        scanf("%d %d", &px[i], &py[i]);
        M = max(M, max(px[i], py[i]));
    }
    int W = M + 1, V = W * W;
    // maska[v] = skup pluseva na kojima leži točka v
    vector<bitset<100>> naX(W), naY(W), maska(V);
    for (int i = 0; i < n; i++) { naX[px[i]].set(i); naY[py[i]].set(i); }
    for (int x = 0; x < W; x++)
        for (int y = 0; y < W; y++) maska[x * W + y] = naX[x] | naY[y];

    vector<double> d(V, 1e18);
    vector<char> gotov(V, 0);
    d[ax * W + ay] = 0;
    for (int korak = 0; korak < V; korak++) {
        int u = -1;
        for (int v = 0; v < V; v++)
            if (!gotov[v] && (u < 0 || d[v] < d[u])) u = v;
        gotov[u] = 1;
        int ux = u / W, uy = u % W;
        for (int v = 0; v < V; v++) {
            if (gotov[v]) continue;
            int vx = v / W, vy = v % W;
            double w = sqrt((double)((ux - vx) * (ux - vx) + (uy - vy) * (uy - vy)));
            if ((maska[u] & maska[v]).any()) w = min(w, (double)t);
            if (d[u] + w < d[v]) d[v] = d[u] + w;
        }
    }
    printf("%.10f\n", d[bx * W + by]);
    return 0;
}
