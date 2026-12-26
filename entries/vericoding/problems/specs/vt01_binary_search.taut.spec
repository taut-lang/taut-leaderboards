// Vericoding Task VT01 (dafnybench / VD0000 & verified_cogen / DJ0001)
// Binary search on a sorted list of integers.

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn binary_search(xs List[Int], target Int) Int
    requires forall i in 0..len(xs) { forall j in i..len(xs) { xs[i] <= xs[j] } }
    ensures result >= -1 && result < len(xs)
    ensures result < 0 || xs[result] == target
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
