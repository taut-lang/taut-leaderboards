// Vericoding Task VT22 (dafnybench / VD0004 FindFirstOccurrence — exact sublist/pattern matching)
// Checks pattern match at an offset and finds the first matching position in a sequence.

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn find_sublist(haystack List[Int], needle List[Int]) Int
    ensures result >= -1
    ensures result < 0
    || (result + len(needle) <= len(haystack) && forall k in 0..len(needle) { haystack[result + k] == needle[k] })
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
