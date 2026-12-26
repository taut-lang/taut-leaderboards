// entries/gantry-benchmarks/kostya/matmul/main.go
// Upstream-aligned kostya/benchmarks/matmul in standard Go.
package main

import (
	"fmt"
	"math"
	"os"
	"strconv"
)

func matgen(n int, seed float64) []float64 {
	tmp := seed / float64(n) / float64(n)
	m := make([]float64, n*n)
	for i := 0; i < n; i++ {
		row := i * n
		fi := float64(i)
		for j := 0; j < n; j++ {
			fj := float64(j)
			m[row+j] = tmp * (fi - fj) * (fi + fj)
		}
	}
	return m
}

func matmul(n int, a, b []float64) []float64 {
	bt := make([]float64, n*n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			bt[j*n+i] = b[i*n+j]
		}
	}
	out := make([]float64, n*n)
	for i := 0; i < n; i++ {
		ai := a[i*n : (i+1)*n]
		oi := out[i*n : (i+1)*n]
		for j := 0; j < n; j++ {
			bj := bt[j*n : (j+1)*n]
			sum := 0.0
			for k := 0; k < n; k++ {
				sum += ai[k] * bj[k]
			}
			oi[j] = sum
		}
	}
	return out
}

func calc(n int) float64 {
	n = (n / 2) * 2
	a := matgen(n, 1.0)
	b := matgen(n, 2.0)
	c := matmul(n, a, b)
	mid := n / 2
	return c[mid*n+mid]
}

func main() {
	n := 100
	if len(os.Args) > 1 {
		v, err := strconv.Atoi(os.Args[1])
		if err != nil || v < 2 {
			fmt.Fprintln(os.Stderr, "invalid matrix dimension")
			os.Exit(1)
		}
		n = v
	}

	left := calc(101)
	right := -18.67
	if math.Abs(left-right) > 0.1 {
		fmt.Fprintf(os.Stderr, "%.6f != %.6f\n", left, right)
		os.Exit(1)
	}

	fmt.Printf("%.6f\n", calc(n))
}
