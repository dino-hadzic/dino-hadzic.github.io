// Shared Memory Switch – algoritam LateQD, O(n log n).
//
// Paketi su jednaki, pa smijemo zamisliti da svaki red šalje NAJNOVIJI paket
// (LIFO). Uz beskonačan spremnik tada je za svaki paket p jednoznačno određena
// sekunda e[p] u kojoj bi bio poslan.
// U stvarnoj sklopci, kad se spremnik prepuni, izbacujemo paket s najvećim e
// (onaj koji bi najdulje zauzimao memoriju). Paket koji nije izbačen bude
// poslan točno u sekundi e[p], pa je cijela simulacija jedna gomila.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, B;
    if (scanf("%d %d", &n, &B) != 2) return 0;
    vector<int> q(n);
    for (auto &x : q) scanf("%d", &x);

    // --- 1. prolaz: beskonačan spremnik, LIFO slanje ---
    vector<vector<int>> stog(n + 1);   // stog[k] = indeksi paketa koji čekaju u redu k
    vector<int> neprazni;              // redovi čiji stog (možda) nije prazan
    vector<char> uPopisu(n + 1, 0);
    vector<int> e(n, 0);               // e[i] = sekunda slanja paketa iz upita i
    int sekunda = 0;                   // broj dosad obrađenih upita -1
    for (int i = 0; i < n; i++) {
        if (q[i] != -1) {
            int k = q[i];
            stog[k].push_back(i);
            if (!uPopisu[k]) { uPopisu[k] = 1; neprazni.push_back(k); }
            continue;
        }
        sekunda++;
        // svaki neprazan red šalje paket s vrha stoga; ukupan posao je O(n)
        // jer svaki obilazak reda pošalje jedan paket
        vector<int> ostaju;
        for (int k : neprazni) {
            e[stog[k].back()] = sekunda;
            stog[k].pop_back();
            if (!stog[k].empty()) ostaju.push_back(k);
            else uPopisu[k] = 0;
        }
        neprazni.swap(ostaju);
    }
    // nakon ulaza slijedi beskonačno mnogo sekundi: stogovi se prazne od vrha
    for (int k : neprazni) {
        int s = sekunda;
        for (int j = (int)stog[k].size() - 1; j >= 0; j--) e[stog[k][j]] = ++s;
    }

    // --- 2. prolaz: spremnik veličine B ---
    vector<char> izbacen(n, 0);
    vector<int> salje(sekunda + n + 2, 0);     // salje[s] = broj paketa u spremniku koji odlaze u sekundi s
    priority_queue<pair<int, int>> gomila;     // (e, indeks) primljenih paketa
    int uSpremniku = 0;
    sekunda = 0;
    for (int i = 0; i < n; i++) {
        if (q[i] == -1) {
            sekunda++;
            uSpremniku -= salje[sekunda];
            continue;
        }
        gomila.push({e[i], i});
        salje[e[i]]++;
        uSpremniku++;
        if (uSpremniku > B) {
            // Spremnik je prepunjen pa sadrži bar jedan paket; svi paketi u
            // spremniku imaju e > sekunda, a već poslani e <= sekunda, pa je
            // na vrhu gomile sigurno paket koji je još u spremniku.
            int j = gomila.top().second;
            gomila.pop();
            izbacen[j] = 1;
            salje[e[j]]--;
            uSpremniku--;
        }
    }

    vector<int> odgovor;
    for (int i = 0; i < n; i++)
        if (q[i] != -1 && !izbacen[i]) odgovor.push_back(i + 1);
    printf("%d\n", (int)odgovor.size());
    for (size_t i = 0; i < odgovor.size(); i++) printf("%d%c", odgovor[i], i + 1 < odgovor.size() ? ' ' : '\n');
    if (odgovor.empty()) printf("\n");
    return 0;
}
