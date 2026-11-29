// 2nd Universal Cup, Stage 2: SPb – I "Password"
// Najveći broj znakova koji nisu slova je n (lozinka bez ijednog slova).
// Najmanji: sredina (1 znak za neparan n, 2 za paran) mora biti "ne-slovo",
// a lijevo i desno od nje ostaju dva dijela duljine m; u svakom treba
// barem floor(m / 3) ne-slova i toliko je dovoljno.
#include <cstdio>

int main() {
    long long n;
    if (scanf("%lld", &n) != 1) return 0;

    long long sredina = (n % 2 == 1) ? 1 : 2;  // broj obveznih znakova u sredini
    long long m = (n - sredina) / 2;           // duljina svake od dviju polovica
    long long najmanje = sredina + 2 * (m / 3);
    long long najvise = n;

    printf("%lld %lld\n", najmanje, najvise);
    return 0;
}
