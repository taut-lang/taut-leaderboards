// entries/gantry-benchmarks/http_arena/main.go
// Standard Go net/http readiness server for http-arena/HttpArena (`go-gantry`).
// Supports `/plaintext`, `/json`, and `--self-test` for zero-port CI/smoke verification.
package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"os"
)

type jsonMsg struct {
	Message string `json:"message"`
}

func handlePlaintext(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Content-Type", "text/plain; charset=utf-8")
	w.WriteHeader(http.StatusOK)
	_, _ = w.Write([]byte("Hello, World!"))
}

func handleJSON(w http.ResponseWriter, r *http.Request) {
	payload, err := json.Marshal(jsonMsg{Message: "Hello, World!"})
	if err != nil {
		w.WriteHeader(http.StatusInternalServerError)
		return
	}
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(http.StatusOK)
	_, _ = w.Write(payload)
}

func main() {
	if len(os.Args) > 1 && os.Args[1] == "--self-test" {
		payload, err := json.Marshal(jsonMsg{Message: "Hello, World!"})
		if err != nil || string(payload) != `{"message":"Hello, World!"}` {
			fmt.Fprintf(os.Stderr, "json self-test failed: %v %s\n", err, string(payload))
			os.Exit(1)
		}
		fmt.Println("HTTP_ARENA_GANTRY_SELFTEST_OK")
		return
	}

	mux := http.NewServeMux()
	mux.HandleFunc("/plaintext", handlePlaintext)
	mux.HandleFunc("/json", handleJSON)

	addr := os.Getenv("HTTP_ADDR")
	if addr == "" {
		addr = ":8080"
	}
	if err := http.ListenAndServe(addr, mux); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
