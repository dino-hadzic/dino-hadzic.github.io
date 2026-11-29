// Brute force: isproba sve rasporede slovo / ne-slovo (bit 1 = ne-slovo) za n <= 22
// i izravno provjerava oba pravila iz teksta zadatka.
#include <cstdio>

int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    int najmanje = n + 1, najvise = -1;
    for (unsigned maska = 0; maska < (1u << n); maska++) {
        bool dobro = true;
        // svaka tri uzastopna znaka sadrže ne-slovo
        for (int i = 0; i + 2 < n && dobro; i++)
            if (((maska >> i) & 7u) == 0) dobro = false;
        // sredina: za neparan n znak (n-1)/2, za paran znakovi n/2-1 i n/2 (0-indeksirano)
        if (n % 2 == 1) {
            if (!((maska >> ((n - 1) / 2)) & 1u)) dobro = false;
        } else {
            if (!((maska >> (n / 2 - 1)) & 1u) || !((maska >> (n / 2)) & 1u)) dobro = false;
        }
        if (!dobro) continue;
        int broj = __builtin_popcount(maska);
        if (broj < najmanje) najmanje = broj;
        if (broj > najvise) najvise = broj;
    }
    printf("%d %d\n", najmanje, najvise);
    return 0;
}
