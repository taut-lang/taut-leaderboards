// Vericoding Task VT12 (dafnybench / verified_cogen — pivot partition invariants)
// Filters and partitions elements around a pivot into <= pivot and > pivot lists.

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn partition_le(xs List[Int], pivot Int) List[Int]
    ensures len(result) <= len(xs)
    ensures forall i in 0..len(result) { result[i] <= pivot }
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>

pub pure fn partition_gt(xs List[Int], pivot Int) List[Int]
    ensures len(result) <= len(xs)
    ensures forall j in 0..len(result) { result[j] > pivot }
{
    var hi List[Int] = []
    var i = 0
    while i < len(xs)
        invariant i >= 0 && i <= len(xs)
        invariant len(hi) <= i
        invariant forall b in 0..len(hi) { hi[b] > pivot }
        decreases len(xs) - i
    {
        let v = xs[i]
        if v > pivot {
            hi.push(v)
        }
        i += 1
    }
    hi
}
