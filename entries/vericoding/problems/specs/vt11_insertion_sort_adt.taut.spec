// Vericoding Task VT11 (dafnybench / verina — verified insertion sort with multiset preservation)
// Sorts an algebraic integer list and proves both sortedness and exact element-count preservation.

// <vc-preamble>
pub enum IntList {
    Nil
    Cons(Int, IntList)
}

pub pure fn adt_is_sorted(xs IntList) Bool {
    match xs {
        IntList.Nil => true
        IntList.Cons(x, rest) => match rest {
            IntList.Nil => true
            IntList.Cons(y, _) => x <= y && adt_is_sorted(rest)
        }
    }
}

pub pure fn adt_count(xs IntList, k Int) Int {
    match xs {
        IntList.Nil => 0
        IntList.Cons(x, rest) => if x == k { 1 + adt_count(rest, k) } else { adt_count(rest, k) }
    }
}

pub pure fn insert_sorted(x Int, xs IntList) IntList {
    match xs {
        IntList.Nil => IntList.Cons(x, IntList.Nil)
        IntList.Cons(y, ys) => if x <= y {
            IntList.Cons(x, IntList.Cons(y, ys))
        } else {
            IntList.Cons(y, insert_sorted(x, ys))
        }
    }
}

pub pure fn insertion_sort(xs IntList) IntList {
    match xs {
        IntList.Nil => IntList.Nil
        IntList.Cons(x, ys) => insert_sorted(x, insertion_sort(ys))
    }
}
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn theorem_insertion_sort_sorted(xs IntList)
    ensures adt_is_sorted(insertion_sort(xs))
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>

pub pure fn theorem_insertion_sort_permutation(xs IntList, k Int)
    ensures adt_count(insertion_sort(xs), k) == adt_count(xs, k)
{
    match xs {
        IntList.Nil => {}
        IntList.Cons(x, ys) => {
            theorem_insertion_sort_permutation(ys, k)
            lemma_insert_count(x, insertion_sort(ys), k)
        }
    }
}
