I'd start with **Go**.

Go is a small language with garbage collection, so coming from Python you mainly have to get used to static types, explicit error handling and its concurrency model (goroutines and channels). It is widely used for web services and infrastructure tools, and it compiles to a single binary that is easy to deploy. (unverified, from memory)

Rust has no garbage collector. Instead the compiler enforces ownership and borrowing rules, which gives you speed, predictable latency and strong safety guarantees, but usually takes considerably longer to become productive in. (unverified, from memory)

For typical backend work (APIs, databases, queues) you will probably be useful sooner in Go, and Rust's extra control rarely decides the outcome there. Choose Rust instead if you expect performance-critical or low-level work, want to write native extensions for Python, or mainly want to learn how memory management works. (my inference, from the two paragraphs above, which are themselves from memory)

If you have particular employers or a project in mind, check which language they use. That could easily outweigh all of the above.
