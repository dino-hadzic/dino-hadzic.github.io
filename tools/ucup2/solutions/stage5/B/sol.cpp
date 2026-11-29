// UCup 2, Stage 5 (Northern), B. Banshee
// Binarno pretraživanje po vremenu T + pohlepna provjera zdesna nalijevo.
// Sve se računa u cijelim brojevima, u jedinici 1/2100 s:
//   let duljine 1 traje 1/5.25 s = 400 jedinica, jedan hitac 0.89 s = 1869 jedinica.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const ll LET = 400;      // vrijeme leta po jedinici duljine
const ll HITAC = 1869;   // trajanje jednog hica
const ll DOMET = 6;      // domet banshee
const ll STETA = 24;     // šteta jednog hica (2 projektila po 12)

int n;
ll m;
vector<ll> dolazak;      // dolazak[i] = vrijeme leta do najbliže točke s koje se zgrada i može gađati
vector<ll> treba;        // treba[i] = broj hitaca potreban za zgradu i

// Može li najviše m bansheeja uništiti sve zgrade do trenutka T?
bool moze(ll T) {
    ll zaliha = 0;       // neraspoređeni hici već "kupljenih" bansheeja (svi stoje desno od trenutne zgrade)
    ll kupljeno = 0;     // broj upotrijebljenih bansheeja
    for (int i = n - 1; i >= 0; --i) {
        if (zaliha >= treba[i]) {
            zaliha -= treba[i];
            continue;
        }
        ll manjak = treba[i] - zaliha;
        // nova banshee kojoj je zgrada i najdalja meta stigne ispaliti k hitaca
        ll k = T >= dolazak[i] ? (T - dolazak[i]) / HITAC : 0;
        if (k == 0) return false;
        ll nove = (manjak + k - 1) / k;
        kupljeno += nove;
        if (kupljeno > m) return false;
        zaliha = nove * k - manjak;
    }
    return true;
}

int main() {
    int t;
    if (scanf("%d", &t) != 1) return 0;
    while (t--) {
        scanf("%d %lld", &n, &m);
        dolazak.assign(n, 0);
        treba.assign(n, 0);
        ll ukupno = 0;
        for (int i = 0; i < n; ++i) {
            ll l, r, h, s;
            scanf("%lld %lld %lld %lld", &l, &r, &h, &s);
            dolazak[i] = LET * max(0LL, l - DOMET);
            treba[i] = (h + s + STETA - 1) / STETA;
            ukupno += treba[i];
        }
        // gornja granica: jedna banshee sama odradi sve hice i doleti do zadnje zgrade
        ll lo = 0, hi = dolazak[n - 1] + HITAC * ukupno;
        while (lo < hi) {
            ll mid = lo + (hi - lo) / 2;
            if (moze(mid)) hi = mid; else lo = mid + 1;
        }
        // ispis lo / 2100 na 6 decimala, bez pomičnog zareza
        ll cijeli = lo / 2100, ost = lo % 2100;
        ll mikro = (ost * 2000000 + 2100) / 4200;   // zaokruženo ost/2100 * 10^6
        if (mikro == 1000000) { ++cijeli; mikro = 0; }
        printf("%lld.%06lld\n", cijeli, mikro);
    }
    return 0;
}
