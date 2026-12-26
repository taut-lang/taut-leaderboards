;; Companion deterministic IEEE-754 FP64 matrix multiply (N x N, N <= 128) returning scaled u32 checksum
(module
    (memory 16 16)

    (func (export "run") (param $n i32) (result i32)
        (local $i i32)
        (local $j i32)
        (local $k i32)
        (local $nn i32)
        (local $off_b i32)
        (local $off_c i32)
        (local $sum f64)
        (local $acc f64)
        (if (i32.gt_u (local.get $n) (i32.const 128))
            (then (unreachable))
        )
        (local.set $nn (i32.mul (local.get $n) (local.get $n)))
        (local.set $off_b (i32.shl (local.get $nn) (i32.const 3)))
        (local.set $off_c (i32.shl (local.get $off_b) (i32.const 1)))

        ;; Initialize A and B deterministically using exact dyadic 0.125 fractions
        (local.set $i (i32.const 0))
        (block $init_done
            (loop $init
                (br_if $init_done (i32.ge_u (local.get $i) (local.get $nn)))
                (f64.store
                    (i32.shl (local.get $i) (i32.const 3))
                    (f64.mul
                        (f64.convert_i32_u (i32.rem_u (i32.add (i32.mul (local.get $i) (i32.const 7)) (i32.const 3)) (i32.const 13)))
                        (f64.const 0.125)
                    )
                )
                (f64.store
                    (i32.add (local.get $off_b) (i32.shl (local.get $i) (i32.const 3)))
                    (f64.mul
                        (f64.convert_i32_u (i32.rem_u (i32.add (i32.mul (local.get $i) (i32.const 11)) (i32.const 5)) (i32.const 17)))
                        (f64.const 0.125)
                    )
                )
                (local.set $i (i32.add (local.get $i) (i32.const 1)))
                (br $init)
            )
        )

        ;; C = A * B
        (local.set $acc (f64.const 0.0))
        (local.set $i (i32.const 0))
        (block $i_done
            (loop $i_loop
                (br_if $i_done (i32.ge_u (local.get $i) (local.get $n)))
                (local.set $j (i32.const 0))
                (block $j_done
                    (loop $j_loop
                        (br_if $j_done (i32.ge_u (local.get $j) (local.get $n)))
                        (local.set $sum (f64.const 0.0))
                        (local.set $k (i32.const 0))
                        (block $k_done
                            (loop $k_loop
                                (br_if $k_done (i32.ge_u (local.get $k) (local.get $n)))
                                (local.set $sum
                                    (f64.add
                                        (local.get $sum)
                                        (f64.mul
                                            (f64.load (i32.shl (i32.add (i32.mul (local.get $i) (local.get $n)) (local.get $k)) (i32.const 3)))
                                            (f64.load (i32.add (local.get $off_b) (i32.shl (i32.add (i32.mul (local.get $k) (local.get $n)) (local.get $j)) (i32.const 3))))
                                        )
                                    )
                                )
                                (local.set $k (i32.add (local.get $k) (i32.const 1)))
                                (br $k_loop)
                            )
                        )
                        (f64.store
                            (i32.add (local.get $off_c) (i32.shl (i32.add (i32.mul (local.get $i) (local.get $n)) (local.get $j)) (i32.const 3)))
                            (local.get $sum)
                        )
                        (local.set $acc (f64.add (local.get $acc) (local.get $sum)))
                        (local.set $j (i32.add (local.get $j) (i32.const 1)))
                        (br $j_loop)
                    )
                )
                (local.set $i (i32.add (local.get $i) (i32.const 1)))
                (br $i_loop)
            )
        )
        ;; Exact integer checksum (acc * 64 is exact for dyadic 0.125 inputs)
        (i32.trunc_f64_u (f64.mul (local.get $acc) (f64.const 64.0)))
    )
)
