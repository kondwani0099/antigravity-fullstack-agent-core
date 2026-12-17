---
name: golang
description: Guidance for building idiomatic Go (Golang) backend services, HTTP handlers (net/http, Gin, Chi), context propagation, error wrapping, parameterized SQL, concurrency safety, and Go security/testing.
---

# Go (Golang) Skill Directive

<GUIDELINES>
1. **Standard Project Layout**: Organize services cleanly using `cmd/<app>/main.go` for entrypoints and `internal/` for private application packages (`internal/handler/`, `internal/service/`, `internal/repository/`, `internal/model/`, `internal/config/`). Keep handlers thin and delegate business logic to stateless services.
2. **Explicit Error Handling**: Always check returned errors; never discard them with `_` unless explicitly documented. Wrap errors with context using `fmt.Errorf("operation: %w", err)` and inspect sentinel/typed errors with `errors.Is` / `errors.As`. Never panic in request handlers or libraries.
3. **Context Propagation**: Accept `ctx context.Context` as the first parameter in all I/O, HTTP, and database functions. Honor cancellation and timeouts (`context.WithTimeout`), and never store `context.Context` inside structs.
4. **Input Validation & Parameterized Queries**: Decode HTTP JSON with bounded body readers (`http.MaxBytesReader`) and explicit struct validation. Use parameterized SQL queries (`$1`, `?`) via `database/sql`, `pgx`, or `sqlc`—never interpolate user input into query strings.
5. **Concurrency Safety**: Guard shared mutable state with `sync.Mutex` / `sync.RWMutex` or channels, prevent goroutine leaks by tying goroutines to `ctx.Done()`, and always verify concurrent code with `go test -race ./...`.
6. **Quality, Testing & Security**: Write table-driven unit tests (`*_test.go`) and handler tests with `net/http/httptest`. Run `gofmt`, `go vet ./...`, `go test -race ./...`, `golangci-lint run`, `gosec`, and `govulncheck ./...`.
</GUIDELINES>
