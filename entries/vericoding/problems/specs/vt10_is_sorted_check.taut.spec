// Vericoding Task VT10 (verina — sortedness predicate verifier)
// Decides whether a list is monotonically non-decreasing.

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn is_sorted_list(xs List[Int]) Bool
    ensures !result || forall i in 0..len(xs) - 1 { xs[i] <= xs[i + 1] }
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
