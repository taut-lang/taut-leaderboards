// Vericoding Task VT06 (dafnybench / humaneval — first-occurrence linear scan)
// Finds the smallest index i where xs[i] == target, or -1 if target is absent.

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn linear_search_first(xs List[Int], target Int) Int
    ensures result >= -1 && result < len(xs)
    ensures result < 0 || xs[result] == target
    ensures result < 0 || forall j in 0..result { xs[j] != target }
    ensures result >= 0 || forall j in 0..len(xs) { xs[j] != target }
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
