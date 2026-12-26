// Vericoding Task VT20 (apps / verina — closed interval overlap and hull merge)
// Verifies closed integer interval validity, overlap symmetry, and exact union hull bounds.

// <vc-preamble>
pub record Interval {
    pub lo Int
    pub hi Int
}

impl Interval {
    pub pure fn new(lo Int, hi Int) Interval
        requires lo <= hi
        ensures result.lo == lo && result.hi == hi
    {
        Interval { lo = lo, hi = hi }
    }

    pub pure fn contains(self, x Int) Bool
        requires self.lo <= self.hi
        ensures result == (x >= self.lo && x <= self.hi)
    {
        x >= self.lo && x <= self.hi
    }

    pub pure fn overlaps(self, other Interval) Bool
        requires self.lo <= self.hi && other.lo <= other.hi
        ensures result == (self.lo <= other.hi && other.lo <= self.hi)
    {
        self.lo <= other.hi && other.lo <= self.hi
    }
    // </vc-preamble>

    // <vc-helpers>
// </vc-helpers>

    // <vc-spec>
    pub pure fn merge_overlapping(self, other Interval) Interval
        requires self.lo <= self.hi && other.lo <= other.hi
        requires self.overlaps(other)
        ensures result.lo <= result.hi
        ensures result.lo <= self.lo && result.lo <= other.lo
        ensures result.hi >= self.hi && result.hi >= other.hi
        ensures result.lo == self.lo || result.lo == other.lo
        ensures result.hi == self.hi || result.hi == other.hi
    // </vc-spec>
    // <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
}
