// Vericoding Task VT16 (dafnybench / VD0003 IterativeDivMod — Euclidean division and remainder)
// Computes quotient q and remainder r satisfying q * y + r == x and 0 <= r < y.

// <vc-preamble>
pub record DivMod {
    pub q Int
    pub r Int
}

impl DivMod {
    pub pure fn new(q Int, r Int) DivMod
        requires q >= 0 && r >= 0
        ensures result.q == q && result.r == r
    {
        DivMod { q = q, r = r }
    }
}
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn iterative_div_mod(x Int, y Int) DivMod
    requires x >= 0 && x <= 1000000000
    requires y > 0 && y <= 1000000000
    ensures result.q >= 0 && result.r >= 0 && result.r < y
    ensures result.q * y + result.r == x
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
