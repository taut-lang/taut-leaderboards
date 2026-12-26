// entries/carve-benchmarks/svcomp_readiness/cxx26_contracts.cpp
// C++26 P2900R14 pre/post contract verification sample for `carve --verify-c -std=c++26 -fcontracts`.
// Demonstrates both PROVED (`bounded_triangle_ok`) and REFUTED (`bounded_triangle_bad_post`) with concrete witness.

int bounded_triangle_ok(int n)
    pre(n >= 0 && n <= 8)
    post(r: r >= 0 && r <= 28)
{
    int arr[8] = { 0, 1, 2, 3, 4, 5, 6, 7 };
    int sum = 0;
    for (int i = 0; i < n; ++i) {
        sum += arr[i];
    }
    return sum;
}

int bounded_triangle_bad_post(int n)
    pre(n >= 0 && n <= 8)
    post(r: r <= 20)
{
    int arr[8] = { 0, 1, 2, 3, 4, 5, 6, 7 };
    int sum = 0;
    for (int i = 0; i < n; ++i) {
        sum += arr[i];
    }
    return sum;
}
