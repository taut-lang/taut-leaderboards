// Vericoding Task VT24 (humaneval / verina — two-pointer sorted two-sum)
// Finds distinct indices (i, j) in a bounded sorted list summing to target, or (-1, -1).

// <vc-preamble>
pub record IndexPair {
    pub left  Int
    pub right Int
}

impl IndexPair {
    pub pure fn found(left Int, right Int) IndexPair
        requires left >= 0 && left < right
        ensures result.left == left && result.right == right
    {
        IndexPair { left = left, right = right }
    }

    pub pure fn not_found() IndexPair
        ensures result.left == -1 && result.right == -1
    {
        IndexPair { left = -1, right = -1 }
    }
}
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn two_sum_sorted(xs List[Int], target Int) IndexPair
    requires forall i in 0..len(xs) { xs[i] >= -1000000000 && xs[i] <= 1000000000 }
    requires forall i in 0..len(xs) { forall j in i..len(xs) { xs[i] <= xs[j] } }
    ensures (result.left == -1 && result.right == -1)
    || (result.left >= 0 && result.left < result.right && result.right < len(xs)
    && xs[result.left] + xs[result.right] == target)
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
