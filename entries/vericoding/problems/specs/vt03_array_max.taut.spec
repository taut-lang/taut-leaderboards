// Vericoding Task VT03 (dafnybench / numpy_simple — array maximum)
// Returns the maximum element of a non-empty list of integers.

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn array_max(xs List[Int]) Int
    requires len(xs) > 0
    ensures forall i in 0..len(xs) { result >= xs[i] }
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
