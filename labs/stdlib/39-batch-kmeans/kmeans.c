#include <math.h>
#include <stdint.h>
#include <stdlib.h>

/* One Lloyd update. The caller owns all arrays; n counts sampled values. */
int update(const double *x, size_t n, size_t stride, double *means, size_t k, size_t *labels) {
    if (!x || !n || !stride || !k || !labels || !means || (n-1)>SIZE_MAX/stride) return -1;
    double *totals = calloc(k, sizeof *totals);
    size_t *counts = calloc(k, sizeof *counts);
    if (!totals || !counts) { free(totals); free(counts); return -1; }
    int changed = 0;
    for (size_t i=0; i<n; i++) {
        double p = x[i*stride];
        size_t best = 0;
        for (size_t j=1; j<k; j++)
            if (fabs(p-means[j]) < fabs(p-means[best])) best=j;
        labels[i] = best;
        totals[best] += p;
        counts[best]++;
    }
    for (size_t j=0; j<k; j++) {
        if (!counts[j]) continue;
        double next = totals[j]/counts[j];
        changed |= next != means[j];
        means[j] = next;
    }
    free(totals);
    free(counts);
    return changed;
}
