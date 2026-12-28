This whole answer is from memory. I opened no source for it.

My recommendation is Go.

Go is quicker to pick up after Python. Its syntax is small, its standard library covers HTTP servers and JSON well, and it compiles to a single binary that is easy to deploy. Garbage collection means you rarely manage memory by hand.

Rust gives more control and speed, and it is strong for systems work. It also asks more of you. The ownership and borrowing rules take time to learn, and the compiler will often reject code that you think is correct. Five years of Python will not prepare you for those rules.

A practical path: learn Go first and build one small API. Then decide whether a specific task needs Rust.

Sources: none. This reply is from memory and I opened no source.
