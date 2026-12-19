---
title: "stress your tests"
description: "Most integration tests can be load tests. Run the same test 10,000 times. Or run it once with a much bigger input. What gave? How long did it take?"
discovery: >-
  A reproducible, idempotent integration test can double as a load test. The example
  fixes the random seed and start time for CI, then changes the workload in two
  ways. Run 10,000 iterations with a small input, or keep one iteration and increase
  the input size.

  Once a resource saturates, checking the result is only part of the test. The same
  harness can check throughput, latency and how the system fails under load.
date: 2026-02-09T18:46:00+00:00
notes: ["trust"]
---

Most integration tests can be load tests. I don’t see this done enough.

Good testing advice is clear. "[Write tests. Not too many. Mostly integration.](https://x.com/rauchg/status/807626710350839808)" I add a layer: most tests can be stress tests. Or load tests, if you prefer.

A load test is not defined by tooling, but by intent. It **saturates a constrained resource** (CPU, memory, disk, network) until limits are reached. Assertions move past correctness and into stability, throughput, latency, failure modes.

Integration needs to be reproducible in [ci](/writing/this-is-ci/). Load tests are often excluded because they are considered noisy, slow, or irreproducible. I don’t think integration tests are inherently any of those. When they are, it is usually a design failure. Well-designed integration tests are:

- Deterministic
- Reproducible
- Idempotent

In practice, the difference is configuration:
```
test(iterations=1, size=1, seed=42, start_time=0)
```

Now, let's saturate a resource by growing the iterations.
```
test(iterations=10_000, size=1, seed=random(), start_time=now())
```

Or by increasing the input size:
```
test(iterations=1, size=42, seed=random(), start_time=now())
```

This means you don't [maintain tests twice](/writing/one-test-to-rule-them-all/). The ["best"](https://www.youtube.com/watch?v=RfWGJS7rckk) programming language is often the one you are currently using. The same applies to testing.

Stress your tests.
