**Go**, for most backend work.

- **Quick to learn.** The language is small, and coming from Python you can be writing useful services within a few weeks.
- **Made for this job.** The standard library covers HTTP, JSON and testing well, and goroutines make concurrency much simpler than juggling `asyncio`.
- **Easy to ship.** You get a single binary and fast compiles.
- **Widely used** in cloud and infrastructure work (Docker and Kubernetes are written in it).

The main things you may miss are Python's expressiveness. Error handling is repetitive, and the type system is plainer than you might like.

**Choose Rust instead** if you want to work on performance-critical or low-level things, such as databases, proxies, or extensions that speed up Python code, or if you mainly want to learn how memory works. It gives you more control and stronger compile-time guarantees, but ownership and lifetimes take real time to get comfortable with, and async Rust adds another layer.

If there is a particular job or project you have in mind, tell me, since that could change the answer.
