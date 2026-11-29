// 2nd Universal Cup, Stage 2: SPb – E "Fischer's Chess Guessing Game" (interaktivni zadatak)
// Pohlepna strategija iz službenog rješenja: među svih 960 položaja biramo pokušaj koji
// preostale kandidate dijeli u pretince (po odgovoru 0..8) tako da je najveći pretinac što manji.
#include <bits/stdc++.h>
using namespace std;

// Redoslijed figura kojim razrješavamo izjednačenja (položaji su poredani leksikografski po ovoj abecedi).
// Uz ovaj redoslijed strategija na službenom primjeru postavlja točno iste položaje kao u tekstu zadatka.
static const string ABECEDA = "KRBQN";

static vector<string> polozaj;      // svih 960 početnih položaja
static int podudaranja[960][960];   // podudaranja[i][j] = broj polja na kojima se položaji i, j slažu

static int rang(char c) { return (int)ABECEDA.find(c); }

// Generira sve dopuštene položaje: kralj između topova, lovci na poljima različite parnosti.
static void generiraj() {
    string s = "BBKNNQRR";          // sortirano po ASCII-ju, da next_permutation obiđe sve razmještaje
    do {
        int t1 = s.find('R'), t2 = s.rfind('R'), k = s.find('K');
        int l1 = s.find('B'), l2 = s.rfind('B');
        if (t1 < k && k < t2 && (l1 + l2) % 2 == 1) polozaj.push_back(s);
    } while (next_permutation(s.begin(), s.end()));
    sort(polozaj.begin(), polozaj.end(), [](const string& a, const string& b) {
        for (int i = 0; i < 8; i++)
            if (a[i] != b[i]) return rang(a[i]) < rang(b[i]);
        return false;
    });
    int n = polozaj.size();
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) {
            int c = 0;
            for (int t = 0; t < 8; t++) c += polozaj[i][t] == polozaj[j][t];
            podudaranja[i][j] = c;
        }
}

// Vraća indeks najboljeg pokušaja za skup kandidata S.
// Ključ usporedbe: (veličina najvećeg pretinca, pokušaj nije kandidat, indeks položaja).
static int odaberi(const vector<int>& S) {
    int n = polozaj.size();
    vector<char> jeKandidat(n, 0);
    for (int h : S) jeKandidat[h] = 1;
    int najbolji = -1, najMaks = INT_MAX, najNije = 2;
    for (int g = 0; g < n; g++) {
        int pretinac[9] = {0};
        for (int h : S) pretinac[podudaranja[g][h]]++;
        int maks = *max_element(pretinac, pretinac + 9);
        int nije = jeKandidat[g] ? 0 : 1;
        if (maks < najMaks || (maks == najMaks && nije < najNije)) {
            najMaks = maks;
            najNije = nije;
            najbolji = g;
        }
    }
    return najbolji;
}

int main() {
    generiraj();
    int n = polozaj.size();
    vector<int> svi(n);
    iota(svi.begin(), svi.end(), 0);
    int prviPokusaj = odaberi(svi);  // prvi pokušaj je u svakoj igri isti pa ga računamo jednom

    char rijec[16];
    while (scanf("%15s", rijec) == 1) {
        if (strcmp(rijec, "END") == 0) break;
        int brojIgre;
        scanf("%d", &brojIgre);      // "GAME n"
        vector<int> S = svi;         // kandidati: položaji suglasni sa svim dosadašnjim odgovorima
        for (int korak = 1;; korak++) {
            int g = (korak == 1) ? prviPokusaj : odaberi(S);
            printf("%s\n", polozaj[g].c_str());
            fflush(stdout);
            int odgovor;
            if (scanf("%d", &odgovor) != 1) return 0;
            if (odgovor == 8) break;
            // ostaju samo kandidati koji bi na pokušaj g dali isti odgovor
            vector<int> novi;
            for (int h : S)
                if (podudaranja[g][h] == odgovor) novi.push_back(h);
            S.swap(novi);
            if (S.empty()) return 0; // nemoguće uz ispravan interaktor
        }
    }
    return 0;
}
