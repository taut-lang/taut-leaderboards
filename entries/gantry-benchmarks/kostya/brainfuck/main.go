// entries/gantry-benchmarks/kostya/brainfuck/main.go
// Upstream-aligned kostya/benchmarks/brainfuck in standard Go.
// Strictly follows kostya rules: tape starts at size 1 and doubles dynamically;
// every instruction executes one-by-one (zero instruction squashing).
package main

import (
	"fmt"
	"os"
)

const (
	opInc = iota
	opDec
	opNext
	opPrev
	opPrint
	opJz
	opJnz
)

type printer struct {
	sum1  int
	sum2  int
	quiet bool
}

func (p *printer) reset(quiet bool) {
	p.sum1 = 0
	p.sum2 = 0
	p.quiet = quiet
}

func (p *printer) emit(n int) {
	if p.quiet {
		p.sum1 = (p.sum1 + n) % 255
		if p.sum1 < 0 {
			p.sum1 += 255
		}
		p.sum2 = (p.sum2 + p.sum1) % 255
		if p.sum2 < 0 {
			p.sum2 += 255
		}
	} else {
		fmt.Printf("%c", byte(n&0xff))
	}
}

func (p *printer) checksum() int {
	return (p.sum2 << 8) | p.sum1
}

type program struct {
	ops   []int
	jumps []int
}

func parseProgram(code string) (program, error) {
	ops := make([]int, 0, len(code))
	jumps := make([]int, 0, len(code))
	stack := make([]int, 0, 64)
	for i := 0; i < len(code); i++ {
		switch code[i] {
		case '+':
			ops = append(ops, opInc)
			jumps = append(jumps, 0)
		case '-':
			ops = append(ops, opDec)
			jumps = append(jumps, 0)
		case '>':
			ops = append(ops, opNext)
			jumps = append(jumps, 0)
		case '<':
			ops = append(ops, opPrev)
			jumps = append(jumps, 0)
		case '.':
			ops = append(ops, opPrint)
			jumps = append(jumps, 0)
		case '[':
			openIdx := len(ops)
			ops = append(ops, opJz)
			jumps = append(jumps, 0)
			stack = append(stack, openIdx)
		case ']':
			if len(stack) == 0 {
				return program{}, fmt.Errorf("unmatched ']'")
			}
			openIdx := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			closeIdx := len(ops)
			ops = append(ops, opJnz)
			jumps = append(jumps, openIdx)
			jumps[openIdx] = closeIdx
		}
	}
	if len(stack) > 0 {
		return program{}, fmt.Errorf("unmatched '['")
	}
	return program{ops: ops, jumps: jumps}, nil
}

func (pr program) run(out *printer) {
	tape := make([]int, 1)
	pos := 0
	n := len(pr.ops)
	for pc := 0; pc < n; pc++ {
		switch pr.ops[pc] {
		case opInc:
			tape[pos]++
		case opDec:
			tape[pos]--
		case opNext:
			pos++
			if pos >= len(tape) {
				grown := make([]int, len(tape)*2)
				copy(grown, tape)
				tape = grown
			}
		case opPrev:
			if pos > 0 {
				pos--
			}
		case opPrint:
			out.emit(tape[pos])
		case opJz:
			if tape[pos] <= 0 {
				pc = pr.jumps[pc]
			}
		case opJnz:
			if tape[pos] > 0 {
				pc = pr.jumps[pc]
			}
		}
	}
}

func verify() error {
	const helloBF = "++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>" +
		"---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++."
	const want = "Hello World!\n"

	prog, err := parseProgram(helloBF)
	if err != nil {
		return err
	}
	var pLeft printer
	pLeft.reset(true)
	prog.run(&pLeft)

	var pRight printer
	pRight.reset(true)
	for i := 0; i < len(want); i++ {
		pRight.emit(int(want[i]))
	}
	if pLeft.checksum() != pRight.checksum() {
		return fmt.Errorf("%d != %d", pLeft.checksum(), pRight.checksum())
	}
	return nil
}

func main() {
	if err := verify(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	if len(os.Args) < 2 {
		fmt.Fprintln(os.Stderr, "Expected filename")
		os.Exit(1)
	}
	raw, err := os.ReadFile(os.Args[1])
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	prog, err := parseProgram(string(raw))
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	_, quiet := os.LookupEnv("QUIET")
	var out printer
	out.reset(quiet)
	prog.run(&out)
	if quiet {
		fmt.Printf("Output checksum: %d\n", out.checksum())
	}
}
