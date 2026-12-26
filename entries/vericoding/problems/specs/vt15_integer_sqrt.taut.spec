// Vericoding Task VT15 (dafnybench / verina — integer square root)
// Computes floor(sqrt(n)) for bounded non-negative integers via binary search.

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn isqrt(n Int) Int
    requires n >= 0 && n <= 1000000000
    ensures result >= 0
    ensures result * result <= n
    ensures (result + 1) * (result + 1) > n
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
