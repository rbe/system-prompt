I recommend Go, unless you already know that you need Rust's level of performance or memory control.

**Why Go fits you**

- **You are productive quickly.** The language is small. Coming from Python, you could write a useful service within a few weeks. Rust usually takes months, because ownership and borrowing are new ideas for a Python developer.
- **It is built for typical backend work.** The standard library covers HTTP servers, JSON and testing. Goroutines make it simple to handle many requests at once, without the split between sync and async code that you know from Python.
- **It fixes common Python pains.** You get static types, much faster execution for CPU-heavy code, and a single binary to deploy.
- **It is common in the field.** Docker and Kubernetes are written in Go, and many companies use it for APIs and infrastructure.

**What will annoy you in Go:** you check errors by hand after almost every call, and the language is less expressive than Python.

**When Rust is the better choice**

- You need predictable low latency without garbage collection pauses, for example in a database, a proxy or a trading system.
- You want to speed up Python itself. With PyO3 you can write Python extensions in Rust, as Pydantic does for its core.
- You mainly want to learn how memory and strict type systems work, and you accept slower progress.
- The jobs or team you are aiming for use Rust.

**A cheap way to test this:** rebuild one small Python service you know well in Go, with a few endpoints, a database and a background job. If you find after two weeks that you miss stricter compiler guarantees more than you enjoy the speed of working, try Rust next.

The facts here are from memory, not looked up. The recommendation and the time estimates are my own judgement.
