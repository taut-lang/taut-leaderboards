// Vericoding Task VT04 (numpy_simple / DS0003 NpArgmax)
// Returns the first index attaining the maximum element in a non-empty list.

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn argmax(xs List[Int]) Int
    requires len(xs) > 0
    ensures result >= 0 && result < len(xs)
    ensures forall k in 0..result { xs[result] > xs[k] }
    ensures forall k in result..len(xs) { xs[result] >= xs[k] }
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
