// Vericoding Task VT17 (bignum / VB0000 bignum_Add — binary full-adder and bit-vector ripple carry)
// Adds two equal-length LSB-first bit vectors ({0, 1}) with exact carry conservation.

// <vc-preamble>
pub record FullAdderOut {
    pub bit   Int
    pub carry Int
}

impl FullAdderOut {
    pub pure fn new(bit Int, carry Int) FullAdderOut
        requires (bit == 0 || bit == 1) && (carry == 0 || carry == 1)
        ensures result.bit == bit && result.carry == carry
    {
        FullAdderOut { bit = bit, carry = carry }
    }
}
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn bitvec_add_lsb(a List[Int], b List[Int]) List[Int]
    requires len(a) == len(b)
    requires forall i in 0..len(a) { a[i] == 0 || a[i] == 1 }
    requires forall i in 0..len(b) { b[i] == 0 || b[i] == 1 }
    ensures len(result) == len(a) + 1
    ensures forall i in 0..len(result) { result[i] == 0 || result[i] == 1 }
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
