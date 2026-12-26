// entries/gantry-benchmarks/kostya/base64/main.go
// Upstream-aligned kostya/benchmarks/base64 in standard Go (`encoding/base64`).
package main

import (
	"encoding/base64"
	"fmt"
	"os"
	"strings"
	"time"
)

const (
	strSize = 131072
	tries   = 8192
)

func verify() error {
	fixtures := [][2]string{
		{"hello", "aGVsbG8="},
		{"world", "d29ybGQ="},
	}
	for _, fx := range fixtures {
		encoded := base64.StdEncoding.EncodeToString([]byte(fx[0]))
		if encoded != fx[1] {
			return fmt.Errorf("%q != %q", encoded, fx[1])
		}
		decoded, err := base64.StdEncoding.DecodeString(fx[1])
		if err != nil {
			return err
		}
		if string(decoded) != fx[0] {
			return fmt.Errorf("%q != %q", string(decoded), fx[0])
		}
	}
	return nil
}

func main() {
	if err := verify(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}

	raw := []byte(strings.Repeat("a", strSize))
	str2 := base64.StdEncoding.EncodeToString(raw)
	str3, err := base64.StdEncoding.DecodeString(str2)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}

	sizeEncoded := 0
	encStart := time.Now()
	for i := 0; i < tries; i++ {
		sizeEncoded += len(base64.StdEncoding.EncodeToString(raw))
	}
	encDur := time.Since(encStart).Seconds()

	sizeDecoded := 0
	decStart := time.Now()
	for i := 0; i < tries; i++ {
		decoded, derr := base64.StdEncoding.DecodeString(str2)
		if derr != nil {
			fmt.Fprintln(os.Stderr, derr)
			os.Exit(1)
		}
		sizeDecoded += len(decoded)
	}
	decDur := time.Since(decStart).Seconds()

	fmt.Printf("encode %s... to %s...: %d, %.4f\n",
		string(raw[:4]), str2[:4], sizeEncoded, encDur)
	fmt.Printf("decode %s... to %s...: %d, %.4f\n",
		str2[:4], string(str3[:4]), sizeDecoded, decDur)
}
