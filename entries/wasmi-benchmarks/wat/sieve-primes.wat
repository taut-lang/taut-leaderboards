;; Companion deterministic linear-memory Sieve of Eratosthenes (i32 checksum: count of primes <= N)
(module
    (memory 16 16)

    (func (export "run") (param $n i32) (result i32)
        (local $i i32)
        (local $j i32)
        (local $cnt i32)
        (if (i32.gt_u (local.get $n) (i32.const 1000000))
            (then (unreachable))
        )
        ;; Mark all 0..n as prime (1)
        (memory.fill (i32.const 0) (i32.const 1) (i32.add (local.get $n) (i32.const 1)))
        (i32.store8 (i32.const 0) (i32.const 0))
        (i32.store8 (i32.const 1) (i32.const 0))

        (local.set $i (i32.const 2))
        (block $outer_break
            (loop $outer
                (br_if $outer_break (i32.gt_u (i32.mul (local.get $i) (local.get $i)) (local.get $n)))
                (if (i32.load8_u (local.get $i))
                    (then
                        (local.set $j (i32.mul (local.get $i) (local.get $i)))
                        (block $inner_break
                            (loop $inner
                                (br_if $inner_break (i32.gt_u (local.get $j) (local.get $n)))
                                (i32.store8 (local.get $j) (i32.const 0))
                                (local.set $j (i32.add (local.get $j) (local.get $i)))
                                (br $inner)
                            )
                        )
                    )
                )
                (local.set $i (i32.add (local.get $i) (i32.const 1)))
                (br $outer)
            )
        )

        (local.set $cnt (i32.const 0))
        (local.set $i (i32.const 2))
        (block $sum_break
            (loop $sum_loop
                (br_if $sum_break (i32.gt_u (local.get $i) (local.get $n)))
                (local.set $cnt (i32.add (local.get $cnt) (i32.load8_u (local.get $i))))
                (local.set $i (i32.add (local.get $i) (i32.const 1)))
                (br $sum_loop)
            )
        )
        (local.get $cnt)
    )
)
