/* SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
   SPDX-License-Identifier: AGPL-3.0-only
   SAHANU was created by Petrov Adrian-Marian.
   Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
   Provided "AS IS" WITHOUT WARRANTY. See LICENSE.

   Does sound in a real horn follow the rule of dimension d? Solves the air inside the full horn (length and
   radius) and, separately, a radial wave in dimension d. Prints their largest typical difference.
   gcc -O3 -ffast-math horn-air.c -o horn-air -lm && ./horn-air 5 */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#define C0 343.0
static double push(double t) { double x = (t - 3e-4) / 6e-5; return exp(-x * x); }
int main(int argc, char **argv) {
    double d = argc > 1 ? atof(argv[1]) : 5, tip = .10, length = .55, h = .0005, dt = .5 * h / C0, end = .0028;
    double widest = .004 * pow((tip + length) / tip, (d - 1) / 2);
    if (widest > .14) widest = .14;                      /* far beyond the listening point, before any echo returns */
    int nz = length / h, nr = widest / h + 2, nt = end / dt, at = .20 / h, i, j, n;
    double *p = calloc(nz * nr, 8), *u = calloc((nz + 1) * nr, 8), *w = calloc(nz * (nr + 1), 8);
    double *a = calloc(nt, 8), *b = calloc(nt, 8);
    char *in = calloc(nz * nr, 1);
    for (i = 0; i < nz; i++) for (j = 0; j < nr; j++)
        in[i * nr + j] = (j + .5) * h < .004 * pow((tip + (i + .5) * h) / tip, (d - 1) / 2) && j < nr - 1;
    for (n = 0; n < nt; n++) {
        for (i = 1; i < nz; i++) for (j = 0; j < nr; j++)
            if (in[i * nr + j] && in[(i - 1) * nr + j]) u[i * nr + j] -= dt / h * (p[i * nr + j] - p[(i - 1) * nr + j]);
        for (j = 0; j < nr; j++) if (in[j]) u[j] = push(n * dt);
        for (i = 0; i < nz; i++) for (j = 1; j < nr; j++)
            if (in[i * nr + j] && in[i * nr + j - 1]) w[i * (nr + 1) + j] -= dt / h * (p[i * nr + j] - p[i * nr + j - 1]);
        for (i = 0; i < nz; i++) for (j = 0; j < nr; j++) if (in[i * nr + j]) {
            double r = (j + .5) * h;
            p[i * nr + j] -= C0 * C0 * dt / h * (u[(i + 1) * nr + j] - u[i * nr + j]
                + ((r + h / 2) * w[i * (nr + 1) + j + 1] - (r - h / 2) * w[i * (nr + 1) + j]) / r);
        }
        a[n] = p[at * nr];
    }
    double *q = calloc(nz, 8), *v = calloc(nz + 1, 8);
    for (n = 0; n < nt; n++) {
        for (i = 1; i < nz; i++) v[i] -= dt / h * (q[i] - q[i - 1]);
        v[0] = push(n * dt);
        for (i = 0; i < nz; i++) {
            double x0 = tip + i * h, x1 = x0 + h;
            q[i] -= C0 * C0 * dt * (pow(x1, d - 1) * v[i + 1] - pow(x0, d - 1) * v[i]) * d / (pow(x1, d) - pow(x0, d));
        }
        b[n] = q[at];
    }
    double best = 1e9, top = 0;
    for (n = 0; n < nt; n++) if (fabs(b[n]) > top) top = fabs(b[n]);
    for (i = -8; i <= 8; i++) {                         /* the stepped wall may shift the pulse by a few microseconds */
        double e = 0; int m = 0;
        for (n = 10; n < nt - 10; n++, m++) e += (a[n] - b[n + i]) * (a[n] - b[n + i]);
        e = sqrt(e / m) / top; if (e < best) best = e;
    }
    printf("%gD: difference between the air in the horn and the dimension rule: %.2f%% of the peak\n", d, 100 * best);
    return 0;
}
