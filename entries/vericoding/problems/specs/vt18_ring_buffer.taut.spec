// Vericoding Task VT18 (systems — RingBuffer FIFO capacity and index wrap invariants)
// Fixed-capacity circular buffer proving head/count bounds and non-overflowing wrap-around.

// <vc-preamble>
pub record RingBuffer {
    pub buf   List[Int]
    pub cap   Int
    pub head  Int
    pub count Int
}
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
impl RingBuffer {
    pub pure fn with_capacity(cap Int) RingBuffer
        requires cap > 0 && cap <= 1000000
        ensures result.cap == cap && len(result.buf) == cap
        ensures result.head == 0 && result.count == 0
    // </vc-spec>
    // <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>

    pub pure fn is_empty(self) Bool
        requires self.cap > 0 && len(self.buf) == self.cap
        requires self.head >= 0 && self.head < self.cap
        requires self.count >= 0 && self.count <= self.cap
        ensures result == (self.count == 0)
    {
        self.count == 0
    }

    pub pure fn is_full(self) Bool
        requires self.cap > 0 && len(self.buf) == self.cap
        requires self.head >= 0 && self.head < self.cap
        requires self.count >= 0 && self.count <= self.cap
        ensures result == (self.count == self.cap)
    {
        self.count == self.cap
    }

    pub pure fn push_checked(self, val Int) RingBuffer
        requires self.cap > 0 && self.cap <= 1000000 && len(self.buf) == self.cap
        requires self.head >= 0 && self.head < self.cap
        requires self.count >= 0 && self.count < self.cap
        ensures result.cap == self.cap && len(result.buf) == self.cap
        ensures result.head == self.head && result.count == self.count + 1
    {
        var next_buf = self.buf
        let tail = (self.head + self.count) % self.cap
        next_buf[tail] = val
        RingBuffer { buf = next_buf, cap = self.cap, head = self.head, count = self.count + 1 }
    }

    pub pure fn peek_front(self) Int
        requires self.cap > 0 && len(self.buf) == self.cap
        requires self.head >= 0 && self.head < self.cap
        requires self.count > 0 && self.count <= self.cap
        ensures result == self.buf[self.head]
    {
        self.buf[self.head]
    }

    pub pure fn drop_front(self) RingBuffer
        requires self.cap > 0 && self.cap <= 1000000 && len(self.buf) == self.cap
        requires self.head >= 0 && self.head < self.cap
        requires self.count > 0 && self.count <= self.cap
        ensures result.cap == self.cap && len(result.buf) == self.cap
        ensures result.head >= 0 && result.head < result.cap
        ensures result.count == self.count - 1
    {
        let next_head = (self.head + 1) % self.cap
        RingBuffer { buf = self.buf, cap = self.cap, head = next_head, count = self.count - 1 }
    }
}
