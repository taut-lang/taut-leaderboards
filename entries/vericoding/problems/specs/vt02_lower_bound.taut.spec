// Vericoding Task VT02 (dafnybench / lower_bound)
// First index i in sorted xs such that xs[i] >= target (or len(xs) if all elements < target).

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn lower_bound(xs List[Int], target Int) Int
    requires forall i in 0..len(xs) { forall j in i..len(xs) { xs[i] <= xs[j] } }
    ensures result >= 0 && result <= len(xs)
    ensures forall k in 0..result { xs[k] < target }
    ensures result == len(xs) || xs[result] >= target
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
