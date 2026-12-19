---
title: "write hard things"
description: "Write a compiler. Implement a database. The interesting part for me was finding out how many skills I didn’t know existed until I needed them."
discovery: >-
  Building a database, compiler or virtual machine can expose gaps in a programmer’s
  skills that are hard to anticipate. Arnau Díaz describes where familiar advice
  broke down for him, from keeping functions small in a concurrent state machine to
  applying design patterns while optimizing for cache locality.

  His approach to a systems paper starts with a working implementation. Test the
  invariants, benchmark against alternatives, then try removing state. For
  distributed systems, he points to deterministic simulation and OS-level fault
  injection to check behavior that unit tests missed.
date: 2025-11-09T00:00:00+00:00
notes: ["language"]
featured: true
aliases: ["/posts/writing-hard-things/", "/writing/writing-hard-things/"]
---
I've worked on hard problems: implementing ideas from AI papers, optimizing backend services, chasing networking issues in production and working on databases. Some for work, some for fun.

Building hard things gave me understanding and it gave me skills. Everyone talks about the understanding. Almost nobody talks about the skills. I did not know most of them existed until I built something that needed them.

Understanding:

> What I cannot create I don't understand! - Richard Feynman

Skills:

> Know how to solve every problem that has been solved. - Richard Feynman

Write hard things. Build a VM from scratch. Write a compiler. Implement a database. I have not found anywhere else that teaches the same things.

## Easy advice

Most programming advice is written for easy problems, and every time I took it to a hard one it fell apart.

I tried "keep functions small" on a concurrent [state machine](https://raft.github.io/raft.pdf). I tried "use design patterns" while optimizing for cache locality. I tried "write tests first" before I knew [how to solve](https://en.wikipedia.org/wiki/How_to_Solve_It) the problem at all. None of it worked.

Unit testing did not get me far on distributed systems or databases either. What did: [formal methods](https://groups.csail.mit.edu/tds/papers/Lynch/Lifetime_Contributions_Book-1.pdf), [deterministic simulation testing](https://notes.eatonphil.com/2024-08-20-deterministic-simulation-testing.html), [OS-level fault injection](https://antithesis.com), and the kind of [deep analysis](https://jepsen.io) that actually validates correctness.

The ["clean code"](https://www.computerenhance.com/p/clean-code-horrible-performance) abstractions that help on simple problems become the bottleneck in systems programming. A memory allocator isn't clean. It is pointer arithmetic and bit manipulation and low-level operations, and it can still be [readable](/writing/code-readability/): the code shows what it does, why, and which invariants it holds.

Simplifying a paper is hard. What has worked for me: implement it first as I understand it, write the tests and the benchmarks, compare it against the alternatives, prove it. Iterate on the [invariants and properties](/writing/invariants/) until you have squeezed them down to a local minimum. Then simplify: remove state, improve efficiency. Get that far and you have a new result. Publish it.

There is more of this around than I expected. Workflows, manual memory management, concurrency runtimes, network protocols. Public APIs for tools other people depend on. Debugging and performance tracing.

## Hard advice

I could not understand any of it without implementing it. I could not simplify anything before making it work. I could not test until I knew what correctness meant there and how to check it reliably. I profiled and debugged a lot. I read assembly, targeted a second architecture, and opened a math book more than once.

- code: [algorithms](https://courses.csail.mit.edu/6.006/fall11/notes.shtml), [Codeforces](https://codeforces.com/blog/entry/125210), [competitive programming](https://cses.fi/book/index.php), [Project Euler](https://projecteuler.net)
- study: [databases](https://15445.courses.cs.cmu.edu/fall2025/), [distributed systems](https://pdos.csail.mit.edu/6.824/schedule.html), [operating systems](https://pdos.csail.mit.edu/6.1810/2024/schedule.html)
- hack: [hack](https://www.catb.org/~esr/faqs/hacker-howto.html) PyTorch, React, Kubernetes, Postgres, Kafka
- write: start a blog, share guides, write down what you learned, help your teammates

Write hard things.
