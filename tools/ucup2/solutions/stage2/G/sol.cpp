// Graph Cuts (2nd Universal Cup, Stage 2: SPb, zadatak G)
// Drugo sluzbeno rjesenje: svaki brid pripada kraju s vecim pocetnim stupnjem ("vlasniku").
// Vlasnik drzi svoje bridove razvrstane po boji drugog kraja, pa promjena boje vrha v
// dira samo bridove ciji je v "nizi" kraj, a takvih je najvise sqrt(2m).
// Ukupno O(m + q * sqrt(m)).
#include <bits/stdc++.h>
using namespace std;

int n, m;
vector<int> eu, ev;        // krajevi bridova
vector<int> own, low;      // vlasnik brida (veci stupanj) i drugi kraj
vector<char> alive;        // brid jos nije obrisan
vector<char> col;          // col[v] = 1 ako je v u skupu U

// Bridovi vlasnika w leze u arr[st[w] .. st[w]+sz[w]-1];
// prvih z[w] imaju nizi kraj boje 0, ostali nizi kraj boje 1.
vector<int> arr, pos, st, sz, z;
// Bridovi kojima je v nizi kraj: inl[ist[v] .. ist[v+1]-1] (najvise sqrt(2m) njih).
vector<int> inl, ist;

vector<int> cand;          // lijeni stog vrhova koji mozda imaju brid u rezu
vector<char> inCand;

// Ima li w medu svojim bridovima neki ciji je drugi kraj suprotne boje?
inline bool hasCut(int w) {
    return col[w] ? z[w] > 0 : sz[w] - z[w] > 0;
}

inline void pushCand(int w) {
    if (!inCand[w] && hasCut(w)) {
        inCand[w] = 1;
        cand.push_back(w);
    }
}

inline void swapPos(int i, int j) {
    if (i == j) return;
    swap(arr[i], arr[j]);
    pos[arr[i]] = i;
    pos[arr[j]] = j;
}

// Promjena boje vrha v (upiti "+ v" i "- v").
void flip(int v) {
    col[v] ^= 1;
    for (int k = ist[v]; k < ist[v + 1]; k++) {
        int e = inl[k];
        if (!alive[e]) continue;
        int w = own[e];
        if (col[v]) {
            // brid seli iz dijela "boja 0" u dio "boja 1"
            swapPos(pos[e], st[w] + z[w] - 1);
            z[w]--;
        } else {
            swapPos(pos[e], st[w] + z[w]);
            z[w]++;
        }
        pushCand(w);
    }
    // vlastite bridove vrha v ne diramo: samo se promijenilo koji je dio "suprotan"
    pushCand(v);
}

// Upit "?": vrati i obrisi neki brid reza ili vrati 0.
int query() {
    while (!cand.empty()) {
        int w = cand.back();
        if (!hasCut(w)) {
            inCand[w] = 0;
            cand.pop_back();
            continue;
        }
        int last = st[w] + sz[w] - 1, e;
        if (col[w] == 0) {
            // uzmi zadnji brid dijela "boja 1" (to je ujedno zadnji u nizu)
            e = arr[last];
        } else {
            // uzmi zadnji brid dijela "boja 0" i rupu popuni zadnjim bridom niza
            int p = st[w] + z[w] - 1;
            e = arr[p];
            swapPos(p, last);
            z[w]--;
        }
        sz[w]--;
        alive[e] = 0;
        return e + 1;
    }
    return 0;
}

int main() {
    if (scanf("%d %d", &n, &m) != 2) return 0;
    eu.resize(m); ev.resize(m);
    vector<int> deg(n + 1, 0);
    for (int i = 0; i < m; i++) {
        scanf("%d %d", &eu[i], &ev[i]);
        deg[eu[i]]++; deg[ev[i]]++;
    }
    own.resize(m); low.resize(m);
    alive.assign(m, 1);
    col.assign(n + 1, 0);
    st.assign(n + 2, 0); sz.assign(n + 1, 0); z.assign(n + 1, 0);
    ist.assign(n + 2, 0);
    for (int i = 0; i < m; i++) {
        int a = eu[i], b = ev[i];
        // vlasnik je kraj s vecim pocetnim stupnjem (izjednacenje po indeksu)
        if (make_pair(deg[a], a) < make_pair(deg[b], b)) swap(a, b);
        own[i] = a; low[i] = b;
        sz[a]++;
        ist[b + 1]++;
    }
    for (int v = 1; v <= n; v++) {
        st[v + 1] = st[v] + sz[v];
        ist[v + 1] += ist[v];
    }
    arr.resize(m); pos.resize(m); inl.resize(m);
    {
        vector<int> f1(st.begin(), st.end()), f2(ist.begin(), ist.end());
        for (int i = 0; i < m; i++) {
            pos[i] = f1[own[i]]++;
            arr[pos[i]] = i;
            inl[f2[low[i]]++] = i;
        }
    }
    // na pocetku je U prazan: svi vrhovi imaju boju 0, pa su svi bridovi u dijelu "boja 0"
    for (int v = 1; v <= n; v++) z[v] = sz[v];
    inCand.assign(n + 1, 0);

    int q;
    if (scanf("%d", &q) != 1) q = 0;
    string out;
    while (q--) {
        char c;
        scanf(" %c", &c);
        if (c == '?') {
            out += to_string(query());
            out += '\n';
        } else {
            int v;
            scanf("%d", &v);
            flip(v);
        }
    }
    fputs(out.c_str(), stdout);
    return 0;
}
