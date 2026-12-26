// Vericoding Task VT07 (numpy_triple / verified_cogen — bounded monotonic prefix sums)
// Computes running prefix sums over bounded non-negative integers with overflow safety.

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn prefix_sums(xs List[Int]) List[Int]
    requires len(xs) <= 100000
    requires forall i in 0..len(xs) { xs[i] >= 0 && xs[i] <= 1000000 }
    ensures len(result) == len(xs)
    ensures forall i in 0..len(result) { result[i] >= 0 }
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
