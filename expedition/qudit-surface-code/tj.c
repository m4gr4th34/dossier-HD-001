/* exact two-junction tree: for each listed row i, min over (w1,w2) of f1[i,w1]+d[w1,w2]+f2[i,w2]
   pruned with lower bounds; updates c,w1,w2 in place if better. */
#include <float.h>
void tj(int ni, const long *idx, int N, const double *f1, const double *f2, const double *d,
        double *c, long *w1, long *w2) {
    for (int t = 0; t < ni; t++) {
        long i = idx[t]; const double *a = f1 + i * N, *b = f2 + i * N;
        double m2 = DBL_MAX; for (int v = 0; v < N; v++) if (b[v] < m2) m2 = b[v];
        double best = c[i]; long bu = w1[i], bv = w2[i];
        for (int u = 0; u < N; u++) {
            double au = a[u]; if (au + m2 >= best) continue;
            const double *du = d + (long)u * N;
            for (int v = 0; v < N; v++) { double s = au + du[v] + b[v]; if (s < best) { best = s; bu = u; bv = v; } }
        }
        c[i] = best; w1[i] = bu; w2[i] = bv;
    }
}
