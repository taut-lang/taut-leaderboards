// entries/carve-benchmarks/kostya/matmul.cpp
// Upstream-aligned kostya/benchmarks/matmul in standalone ISO C++23 (strict IEEE-754).
// Self-checks |calc(101) - (-18.67)| <= 0.1, then multiplies transposed n x n FP64 matrices.

#include <math.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <vector>

namespace {

std::vector<double> matgen(int n, double seed) {
    const double tmp = seed / static_cast<double>(n) / static_cast<double>(n);
    std::vector<double> m(static_cast<size_t>(n) * static_cast<size_t>(n), 0.0);
    for (int i = 0; i < n; ++i) {
        const size_t row = static_cast<size_t>(i) * static_cast<size_t>(n);
        const double fi = static_cast<double>(i);
        for (int j = 0; j < n; ++j) {
            const double fj = static_cast<double>(j);
            m[row + static_cast<size_t>(j)] = tmp * (fi - fj) * (fi + fj);
        }
    }
    return m;
}

std::vector<double> matmul(int n, const std::vector<double>& a, const std::vector<double>& b) {
    const size_t un = static_cast<size_t>(n);
    std::vector<double> bt(un * un, 0.0);
    for (size_t i = 0; i < un; ++i) {
        for (size_t j = 0; j < un; ++j) {
            bt[j * un + i] = b[i * un + j];
        }
    }
    std::vector<double> out(un * un, 0.0);
    for (size_t i = 0; i < un; ++i) {
        const double* ai = &a[i * un];
        double* oi = &out[i * un];
        for (size_t j = 0; j < un; ++j) {
            const double* bj = &bt[j * un];
            double sum = 0.0;
            for (size_t k = 0; k < un; ++k) {
                sum += ai[k] * bj[k];
            }
            oi[j] = sum;
        }
    }
    return out;
}

double calc(int n_in) {
    const int n = (n_in / 2) * 2;
    const auto a = matgen(n, 1.0);
    const auto b = matgen(n, 2.0);
    const auto c = matmul(n, a, b);
    const size_t mid = static_cast<size_t>(n / 2);
    return c[mid * static_cast<size_t>(n) + mid];
}

}  // namespace

int main(int argc, char** argv) {
    const int n = (argc > 1) ? atoi(argv[1]) : 100;
    const double left = calc(101);
    const double right = -18.67;
    if (fabs(left - right) > 0.1) {
        fprintf(stderr, "%.6f != %.6f\n", left, right);
        return 1;
    }
    const double ans = calc(n);
    printf("%.6f\n", ans);
    return 0;
}
