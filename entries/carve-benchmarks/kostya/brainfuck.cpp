// entries/carve-benchmarks/kostya/brainfuck.cpp
// Upstream-aligned kostya/benchmarks/brainfuck in standalone ISO C++23.
// Strictly follows kostya rules: tape starts at size 1 and doubles dynamically;
// every instruction executes one-by-one (zero instruction squashing / zero-loop hacks);
// verifies Hello World checksum before running input file; honors QUIET env var.

#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <vector>

namespace {

enum class OpKind : int { Inc, Dec, Next, Prev, Print, Jz, Jnz };

class Printer {
    int sum1_ = 0;
    int sum2_ = 0;

public:
    bool quiet;
    explicit Printer(bool q) : quiet(q) {}

    void emit(int n) {
        if (quiet) {
            sum1_ = (sum1_ + n) % 255;
            if (sum1_ < 0) sum1_ += 255;
            sum2_ = (sum2_ + sum1_) % 255;
            if (sum2_ < 0) sum2_ += 255;
        } else {
            putchar(n & 0xFF);
            fflush(stdout);
        }
    }

    int checksum() const { return (sum2_ << 8) | sum1_; }
};

class Program {
    std::vector<OpKind> ops_;
    std::vector<size_t> jumps_;

public:
    Program(const char* code, size_t len) {
        std::vector<size_t> stack;
        for (size_t i = 0; i < len; ++i) {
            const char c = code[i];
            if (c == '+') {
                ops_.push_back(OpKind::Inc);
                jumps_.push_back(0);
            } else if (c == '-') {
                ops_.push_back(OpKind::Dec);
                jumps_.push_back(0);
            } else if (c == '>') {
                ops_.push_back(OpKind::Next);
                jumps_.push_back(0);
            } else if (c == '<') {
                ops_.push_back(OpKind::Prev);
                jumps_.push_back(0);
            } else if (c == '.') {
                ops_.push_back(OpKind::Print);
                jumps_.push_back(0);
            } else if (c == '[') {
                const size_t open_idx = ops_.size();
                ops_.push_back(OpKind::Jz);
                jumps_.push_back(0);
                stack.push_back(open_idx);
            } else if (c == ']') {
                if (stack.empty()) {
                    fprintf(stderr, "unmatched ']'\n");
                    exit(1);
                }
                const size_t open_idx = stack.back();
                stack.pop_back();
                const size_t close_idx = ops_.size();
                ops_.push_back(OpKind::Jnz);
                jumps_.push_back(open_idx);
                jumps_[open_idx] = close_idx;
            }
        }
        if (!stack.empty()) {
            fprintf(stderr, "unmatched '['\n");
            exit(1);
        }
    }

    void run(Printer& printer) const {
        std::vector<int> tape(1, 0);
        size_t pos = 0;
        const size_t n = ops_.size();
        for (size_t pc = 0; pc < n; ++pc) {
            switch (ops_[pc]) {
                case OpKind::Inc:
                    tape[pos] += 1;
                    break;
                case OpKind::Dec:
                    tape[pos] -= 1;
                    break;
                case OpKind::Next:
                    pos += 1;
                    if (pos >= tape.size()) {
                        tape.resize(tape.size() * 2, 0);
                    }
                    break;
                case OpKind::Prev:
                    if (pos > 0) pos -= 1;
                    break;
                case OpKind::Print:
                    printer.emit(tape[pos]);
                    break;
                case OpKind::Jz:
                    if (tape[pos] <= 0) pc = jumps_[pc];
                    break;
                case OpKind::Jnz:
                    if (tape[pos] > 0) pc = jumps_[pc];
                    break;
            }
        }
    }
};

std::vector<char> read_file(const char* path) {
    FILE* f = fopen(path, "rb");
    if (!f) {
        fprintf(stderr, "cannot open file: %s\n", path);
        exit(1);
    }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    std::vector<char> out;
    if (sz > 0) {
        out.resize(static_cast<size_t>(sz));
        size_t got = fread(out.data(), 1, static_cast<size_t>(sz), f);
        out.resize(got);
    }
    fclose(f);
    return out;
}

void verify_self() {
    const char* hello_bf =
        "++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>"
        "---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++.";
    Printer p_left(true);
    Program(hello_bf, strlen(hello_bf)).run(p_left);

    Printer p_right(true);
    const char* want = "Hello World!\n";
    for (size_t i = 0; want[i] != '\0'; ++i) {
        p_right.emit(static_cast<unsigned char>(want[i]));
    }
    if (p_left.checksum() != p_right.checksum()) {
        fprintf(stderr, "self-check failed: %d != %d\n",
                p_left.checksum(), p_right.checksum());
        exit(1);
    }
}

}  // namespace

int main(int argc, char** argv) {
    verify_self();
    if (argc < 2) {
        fprintf(stderr, "Expected filename\n");
        return 1;
    }
    const std::vector<char> code = read_file(argv[1]);
    Printer printer(getenv("QUIET") != nullptr);
    Program(code.data(), code.size()).run(printer);
    if (printer.quiet) {
        printf("Output checksum: %d\n", printer.checksum());
    }
    return 0;
}
