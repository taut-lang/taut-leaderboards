// Vericoding Task VT19 (systems — BoundedStack LIFO invariants)
// Fixed-capacity preallocated stack proving capacity bounds, LIFO slot write identity, and pop decrement.

// <vc-preamble>
pub record BoundedStack {
    pub buf List[Int]
    pub top Int
    pub cap Int
}
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
impl BoundedStack {
    pub pure fn with_capacity(cap Int) BoundedStack
        requires cap > 0 && cap <= 1000000
        ensures result.cap == cap && len(result.buf) == cap && result.top == 0
    // </vc-spec>
    // <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>

    pub pure fn size(self) Int
        requires self.cap > 0 && len(self.buf) == self.cap
        requires self.top >= 0 && self.top <= self.cap
        ensures result == self.top
    {
        self.top
    }

    pub pure fn push_item(self, val Int) BoundedStack
        requires self.cap > 0 && len(self.buf) == self.cap
        requires self.top >= 0 && self.top < self.cap
        ensures result.cap == self.cap && len(result.buf) == self.cap
        ensures result.top == self.top + 1
    {
        let next = write_stack_slot(self.buf, self.top, val)
        BoundedStack { buf = next, top = self.top + 1, cap = self.cap }
    }

    pub pure fn peek_top(self) Int
        requires self.cap > 0 && len(self.buf) == self.cap
        requires self.top > 0 && self.top <= self.cap
        ensures result == self.buf[self.top - 1]
    {
        self.buf[self.top - 1]
    }

    pub pure fn pop_drop(self) BoundedStack
        requires self.cap > 0 && len(self.buf) == self.cap
        requires self.top > 0 && self.top <= self.cap
        ensures result.cap == self.cap && len(result.buf) == self.cap
        ensures result.top == self.top - 1
    {
        BoundedStack { buf = self.buf, top = self.top - 1, cap = self.cap }
    }
}
