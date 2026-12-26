// Vericoding Task VT13 (numpy_triple / humaneval — clamp and absolute difference)
// Clamps x into [lo, hi] and computes exact non-negative absolute difference.

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn clamp_value(x Int, lo Int, hi Int) Int
    requires lo <= hi
    ensures result >= lo && result <= hi
    ensures !(x < lo) || result == lo
    ensures !(x > hi) || result == hi
    ensures !(x >= lo && x <= hi) || result == x
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>

pub pure fn abs_diff(a Int, b Int) Int
    requires a >= -1000000000 && a <= 1000000000
    requires b >= -1000000000 && b <= 1000000000
    ensures result >= 0
    ensures result == a - b || result == b - a
{
    if a >= b { a - b } else { b - a }
}
