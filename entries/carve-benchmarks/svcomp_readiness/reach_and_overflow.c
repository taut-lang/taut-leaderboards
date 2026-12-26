// entries/carve-benchmarks/svcomp_readiness/reach_and_overflow.c
// SV-COMP 2027 NoOverflows / ReachSafety readiness sample for `carve --verify-c`.
// Demonstrates both:
//   - Pre-optimization signed overflow detection (`pick_overflow_bug`: REFUTED before any optimizer can fold `a + 1 > a`)
//   - Sound QF_BV proofs across all 2^64 bitvectors (`clamp_safe`, `midpoint_safe`, `safe_div`, `sat_add_u32`: PROVED)

#include <stdint.h>

int pick_overflow_bug(int a, int b) {
    return a + 1 > a ? (a <= b ? a : b) : a;
}

int clamp_safe(int x, int lo, int hi) {
    if (lo > hi) return lo;
    if (x < lo) return lo;
    if (x > hi) return hi;
    return x;
}

int midpoint_safe(int a, int b) {
    return (a & b) + ((a ^ b) >> 1);
}

int safe_div(int a, int b) {
    if (b == 0) return 0;
    if (a == (-2147483647 - 1) && b == -1) return 2147483647;
    return a / b;
}

uint32_t sat_add_u32(uint32_t a, uint32_t b) {
    uint32_t s = a + b;
    return s < a ? 0xffffffffu : s;
}
