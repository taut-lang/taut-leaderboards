// Vericoding Task VT05 (verina / numpy_triple — simultaneous min and max)
// Computes both minimum and maximum values of a non-empty list in a single linear pass.

// <vc-preamble>
pub record MinMax {
    pub lo Int
    pub hi Int
}

impl MinMax {
    pub pure fn new(lo Int, hi Int) MinMax
        requires lo <= hi
        ensures result.lo == lo && result.hi == hi
    {
        MinMax { lo = lo, hi = hi }
    }
}
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn min_max(xs List[Int]) MinMax
    requires len(xs) > 0
    ensures result.lo <= result.hi
    ensures forall i in 0..len(xs) { result.lo <= xs[i] && xs[i] <= result.hi }
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
