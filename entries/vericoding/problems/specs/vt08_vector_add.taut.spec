// Vericoding Task VT08 (numpy_simple / DS0001 NpAdd — element-wise vector addition)
// Adds two equal-length bounded integer arrays element by element without overflow.

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn vector_add(a List[Int], b List[Int]) List[Int]
    requires len(a) == len(b)
    requires forall i in 0..len(a) { a[i] >= -1000000000 && a[i] <= 1000000000 }
    requires forall i in 0..len(b) { b[i] >= -1000000000 && b[i] <= 1000000000 }
    ensures len(result) == len(a)
    ensures forall i in 0..len(a) { result[i] == a[i] + b[i] }
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
