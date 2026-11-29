// 2nd Universal Cup, Stage 5: Northern – A. Greedy Bipartite Matching
//
// Održavamo "pročišćeni" graf H i jedno njegovo najveće sparivanje.
// Za svaku težinu k = 1..q:
//   1) dodamo bridove težine k čija oba kraja NISU zabranjena
//      (zabranjen = bio je u nekom od dosadašnjih vršnih pokrivača),
//   2) sparivanje iz prethodnog koraka dopunimo do najvećeg povećavajućim
//      putovima (faze: BFS po slojevima + DFS); njegova veličina je odgovor,
//   3) iz zadnjeg (neuspjelog) BFS-a očitamo najmanji vršni pokrivač
//      (Kőnig): lijevi vrhovi koji NISU dosegnuti + desni koji JESU,
//   4) vrhove pokrivača zabranimo i obrišemo bridove kojima su oba kraja
//      u pokrivaču.
// Svaki od q koraka stoji O(n + m) plus faze sparivanja.
#include <bits/stdc++.h>
using namespace std;

static int n, q;
static vector<vector<int>> adj;      // adj[x] = desni susjedi lijevog vrha x (u grafu H)
static vector<int> matchL, matchR;   // par lijevog / desnog vrha ili -1
static vector<int> distL;            // BFS sloj lijevog vrha ili -1 (nedosegnut)
static vector<char> seenR;           // je li desni vrh dosegnut u zadnjem BFS-u
static vector<int> itPtr;            // pokazivač "trenutnog brida" za DFS
static vector<char> bannedL, bannedR;
static vector<int> que;              // red BFS-a; na početku su slobodni lijevi vrhovi
static int freeCount;                // koliko je slobodnih lijevih vrhova na početku reda

// BFS po alternirajućim putovima iz slobodnih lijevih vrhova.
// Vraća true ako je dosegnut neki slobodan desni vrh (postoji povećavajući put).
static bool bfs() {
    que.clear();
    fill(distL.begin(), distL.end(), -1);
    fill(seenR.begin(), seenR.end(), 0);
    for (int x = 0; x < n; x++)
        if (matchL[x] == -1) { distL[x] = 0; que.push_back(x); }
    freeCount = (int)que.size();
    bool found = false;
    for (size_t head = 0; head < que.size(); head++) {
        int x = que[head];
        itPtr[x] = 0;
        for (int y : adj[x]) {
            if (seenR[y]) continue;
            seenR[y] = 1;
            int x2 = matchR[y];
            if (x2 == -1) found = true;          // slobodan desni vrh
            else if (distL[x2] == -1) {          // nastavljamo sparenim bridom
                distL[x2] = distL[x] + 1;
                que.push_back(x2);
            }
        }
    }
    return found;
}

// Iterativni DFS (bez rekurzije) po slojevima BFS-a; povećava sparivanje ako
// nađe put iz slobodnog lijevog vrha root do nekog slobodnog desnog vrha.
static bool augment(int root) {
    static vector<int> stackL, stackR;   // lijevi vrhovi na putu i desni vrhovi između njih
    stackL.clear(); stackR.clear();
    stackL.push_back(root);
    while (!stackL.empty()) {
        int x = stackL.back();
        if (itPtr[x] == (int)adj[x].size()) {   // slijepa ulica: vrh više ne posjećujemo u ovoj fazi
            distL[x] = -1;
            stackL.pop_back();
            if (!stackR.empty()) stackR.pop_back();
            continue;
        }
        int y = adj[x][itPtr[x]++];
        int x2 = matchR[y];
        if (x2 == -1) {
            // našli smo povećavajući put: preokrenemo bridove duž stoga
            stackR.push_back(y);
            for (size_t i = 0; i < stackL.size(); i++) {
                matchL[stackL[i]] = stackR[i];
                matchR[stackR[i]] = stackL[i];
            }
            return true;
        }
        if (distL[x2] == distL[x] + 1) {
            stackR.push_back(y);
            stackL.push_back(x2);
        }
    }
    return false;
}

int main() {
    if (scanf("%d %d", &n, &q) != 2) return 0;
    adj.assign(n, {});
    matchL.assign(n, -1); matchR.assign(n, -1);
    distL.assign(n, -1); seenR.assign(n, 0); itPtr.assign(n, 0);
    bannedL.assign(n, 0); bannedR.assign(n, 0);

    int matchingSize = 0;
    for (int k = 0; k < q; k++) {
        int m;
        if (scanf("%d", &m) != 1) return 0;
        bool added = false;
        for (int i = 0; i < m; i++) {
            int x, y;
            if (scanf("%d %d", &x, &y) != 2) return 0;
            --x; --y;
            // teži brid smije spajati samo vrhove izvan svih dosadašnjih pokrivača
            if (bannedL[x] || bannedR[y]) continue;
            adj[x].push_back(y);
            added = true;
        }

        // Bez novih bridova graf je isti kao nakon prošlog brisanja, a staro
        // sparivanje je u njemu i dalje najveće, pa odgovor ostaje isti.
        if (added) {
            // Dopunjavanje sparivanja: faze dok BFS nalazi povećavajući put.
            while (bfs()) {
                for (int i = 0; i < freeCount; i++)
                    if (augment(que[i])) matchingSize++;
            }
            // Zadnji BFS nije našao povećavajući put, pa je
            //   pokrivač = { lijevi x : distL[x] == -1 } U { desni y : seenR[y] }.
            for (int x = 0; x < n; x++) {
                if (distL[x] != -1) continue;     // dosegnut lijevi vrh nije u pokrivaču
                bannedL[x] = 1;
                // brišemo bridove prema desnim vrhovima pokrivača
                size_t w = 0;
                for (int y : adj[x])
                    if (!seenR[y]) adj[x][w++] = y;
                adj[x].resize(w);
            }
            for (int y = 0; y < n; y++)
                if (seenR[y]) bannedR[y] = 1;
        }
        printf("%d%c", matchingSize, k + 1 == q ? '\n' : ' ');
    }
    if (q == 0) printf("\n");
    return 0;
}
