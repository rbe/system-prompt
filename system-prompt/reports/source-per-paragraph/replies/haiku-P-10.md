With five years of Python, I'd pick **Go** for backend work, unless your goal is systems programming or performance-critical code. Here's why.

**Go fits what backend work needs:**
- It is small. The language has few concepts, and most people can read it after a few days.
- It has a built-in HTTP server, a standard toolchain (`go build`, `go test`, `go fmt`), and fast compilation.
- Concurrency is built in through goroutines and channels, which matters for services that handle many requests.
- Its style is close to Python's in one way: code is usually plain and explicit, so Python habits carry over reasonably well.

**Rust is the stronger choice when:**
- you need very low latency, predictable memory use, or fine control over resources;
- you work on systems software, embedded code, or performance-critical components;
- you are willing to spend a few months fighting the borrow checker before the language feels natural.

Rust gives you more safety guarantees and speed, but it takes longer to become productive. Go lets you ship backend services sooner.

My suggestion: learn Go first, build one small API service with it, and then decide whether Rust is worth the extra effort for your work.
