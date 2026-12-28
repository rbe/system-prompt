Go, for most backend work. You can be productive in it within a few weeks, and it improves on Python where backends usually need it: concurrency, speed, static types, and deployment as a single binary.

| | Go | Rust |
|---|---|---|
| Time until you're useful | Weeks | Months; ownership and borrowing take practice |
| Typical backend use | APIs, network services, cloud tooling | Services where latency or memory use is critical |
| Speed | Much faster than Python for CPU-heavy work | Usually faster still, with no garbage collector pauses |
| Concurrency | Simple: goroutines and channels | Powerful, but async adds complexity |
| What may annoy you | Repetitive error handling, plain type system | Slow compile times, more design effort up front |

Most backend services spend their time waiting for databases and other services, so Rust's extra speed often goes unnoticed there.

Choose Rust instead if one of these is true:

- You want to speed up Python itself. Rust extensions work very well through PyO3; Pydantic's core is built this way.
- You need predictable latency or very low memory use.
- You mainly want to learn how memory and ownership work, and accept slower progress.

If you're learning for a job, check the listings in your area first, because local demand could outweigh all of this.

To start with Go, do the official "A Tour of Go", then rebuild a small Python service you already know, with an HTTP API, a database and a background worker. By the end you'll know whether the language suits you.
