---
title: "snapshots, property and simulation testing"
description: "I had 100% coverage and still shipped a correctness bug. My tests covered the cases I thought of. I needed them to find the ones I hadn't."
discovery: >-
  Full line coverage can still miss correctness bugs. In Rust, a snapshot
  test with `insta` makes changes to an API response visible as a diff. A property
  test with `proptest` generates payment amounts large enough to expose integer
  overflow.

  When the bug depends on operation order, the input to generate is a sequence. The
  bounded array example generates pushes and pops and checks capacity as the array
  changes. Simulation testing was the only one of the three methods that found
  ordering bugs for Díaz.
date: 2025-10-21T00:02:00+00:00
notes: ["trust"]
featured: true
aliases: ["/posts/snapshots/"]
---
Your suite passes. Coverage is 90%. You deploy. It breaks.

Coverage counted lines for me, not bugs. Unit tests checked pieces on their own, not how they behaved together, and they only caught the cases I had already thought of. The best way to avoid a bug is to [not write it](https://www.teamten.com/lawrence/programming/dont-write-bugs.html), but I keep writing them, so I want tests that actually find them.

Most people treat testing as assertions on business rules. That is a small part of it. As I said in [this is ci](/writing/this-is-ci/), correctness needs validating too, and [assertions](/writing/invariants/) plus the three methods below are how I do it.

## Unit tests are not enough

The pyramid puts unit tests at the base. I think that is backwards. Isolated tests missed the interactions that broke things in production for me. Mock-heavy tests checked my mocks. I have sat at 100% coverage and still shipped a correctness bug, which is the worst version of it, because the number told me I was safe.

matklad says it better than I can in [unit and integration tests](https://matklad.github.io/2022/07/04/unit-and-integration-tests.html): unit tests are fast and they miss what matters. His [how to test](https://matklad.github.io/2021/05/31/how-to-test.html) is the methodology I follow. Test the right thing at the right level instead of testing everything at the smallest one. [Testing on the Toilet](https://testing.googleblog.com/2007/01/introducing-testing-on-toilet.html) had the culture right; the wrong kind of testing still buys you false confidence. Google's [risk-driven testing](https://googletesting-test.blogspot.com/2014/05/testing-on-toilet-risk-driven-testing.html) comes at it from the other side: spend the effort where being wrong costs the most.

## Correctness is hard

By correctness, I mean the program cannot reach an invalid state, whatever the input, whatever the path. Any piece of state can be corrupted, overflowed, or misused.

Where I have seen the violations come from:

- type and data misuse: a `u8` wrapping from 255 back to 0, a string treated as a number
- out-of-bounds access: reads and writes past an array boundary, undefined behavior, sometimes a security hole
- reference safety: dangling or null references, crashes, quiet corruption. Rust puts rails around this one

What I defend with:

- invariants: properties that must hold at a given point. "no balance is ever negative". "a reference never points to freed memory". Break one and you are in an impossible state
- types: they try to make invalid states unrepresentable, but most type systems are not strong enough. An `int` will not stop a division by zero or keep an index in range
- [assertions](https://typesanitizer.com/blog/assertions.html): the runtime checks that carry the invariants your types cannot express

The broader version of this is [error handling](https://typesanitizer.com/blog/errors.html): make the bad state unreachable instead of catching it after it happens.

Snapshot, property and simulation testing make those violations visible.

## Snapshot testing

A snapshot test captures the output of something and compares it against a stored copy. I find it best on API contracts, using [insta](https://docs.rs/insta/latest/insta/) in Rust.

The problem it solved for me was maintenance. Change a response format and every test that spells out the shape breaks, whether or not the change was intentional:

```rust
#[test]
fn test_user_api_traditional() {
    let response = get_user(123);
    assert_eq!(response.status, 200);
    // Manual maintenance: update this when API adds fields
    assert_eq!(response.data.name, "John");
    assert_eq!(response.data.email, "john@example.com");
    // What happens when API adds response.data.last_login?
}
```

Capture the whole thing instead:

```rust
#[test]
fn test_user_api_as_snapshot() {
    let response = get_user(123);
    assert_eq!(response.status, 200);

    // Automatically detects any changes to the response structure
    insta::assert_snapshot!(response.data);
}
```

The tool shows you the diff and you accept or reject it. **That makes API evolution explicit instead of accidental.** Jane Street calls this [testing with expectations](https://blog.janestreet.com/testing-with-expectations/) and runs it on everything up to [hardware designs](https://blog.janestreet.com/using-ascii-waveforms-to-test-hardware-designs/).

## Property testing

A property test states something that should always hold, then throws generated inputs at it until it does not. [proptest](https://proptest-rs.github.io/proptest/) is the one I reach for.

My hand-written tests only ever covered the cases I thought of. The payment code was fine under $1000. What about 2,147,483,647?

```rust
#[cfg(test)]
mod tests {
    use proptest::prelude::*;

    proptest! {
        #[test]
        fn test_payment_amount_properties(
            amount in 0..i32::MAX
        ) {
            let payment = Payment::new(amount);

            // Property: payment amount should never be negative
            prop_assert!(payment.amount() >= 0);

            // Property: payment should handle edge cases without overflow
            let doubled = payment.amount() * 2;
            prop_assert!(doubled >= payment.amount());

            // This will catch integer overflow with large numbers
            // like 2,147,483,647 (i32::MAX)
        }
    }
}
```

That found overflow, and array sizes I never tried, and combinations I would never have written by hand. [Look at real bugs](https://typesanitizer.com/blog/bug-analysis.html) and most of them need a specific combination before they show up at all. Pair it with [fuzzing](https://github.com/rust-fuzz/cargo-fuzz) when the input space is wide.

## Simulation testing

Some bugs only showed up in a particular sequence of operations, and a property test on one call never found them. So you build a model, generate random sequences, run them against both the model and the real thing, and check the invariants after every step. Phil Eaton's [deterministic simulation testing](https://notes.eatonphil.com/2024-08-20-deterministic-simulation-testing.html) is the best introduction I know.

```rust
#[cfg(test)]
mod tests {
    use proptest::prelude::*;

    proptest! {
        #[test]
        fn test_bounded_array_simulation(
            operations in prop::collection::vec(any::<Operation>(), 0..1000)
        ) {
            let mut array = BoundedArray::new(100);

            for op in operations {
                match op {
                    Operation::Push(item) => {
                        if !array.full() {
                            array.push(item);
                            // Property: count never exceeds capacity
                            prop_assert!(array.count() <= array.capacity());
                        }
                    }
                    Operation::Pop => {
                        if !array.empty() {
                            array.pop();
                            // Property: count never goes negative
                            prop_assert!(array.count() >= 0);
                        }
                    }
                }
            }
        }
    }
}
```

It also sidesteps the [database teardown](https://calpaterson.com/against-database-teardown.html) problem. You exercise real interactions without rebuilding the world between every test.

[TigerBeetle](https://www.amplifypartners.com/blog-posts/why-tigerbeetle-is-the-most-interesting-database-in-the-world) runs this against their database invariants under sequences no human would write, and their [descent into the vortex](https://tigerbeetle.com/blog/2025-02-13-a-descent-into-the-vortex/) shows how far it goes. A simulation can run for hours and cover millions of combinations, and it is the only thing here that has ever found me an ordering bug.

## Putting it together

- snapshot tests catch changes to contracts and to output
- property tests catch broken invariants, preconditions and postconditions
- simulation tests walk a tree of states you would never enumerate

None of it worked for me without assertions underneath:

```zig
pub fn push(array: *BoundedArray, item: T) void {
    assert(!array.full());  // Precondition
    array.buffer[array.count_u32] = item;
    array.count_u32 += 1;
    assert(array.count() == array.count_u32);  // Postcondition
}
```

Assertions make impossible states impossible. Tests make changes visible. CI makes both somebody's problem before it becomes a user's problem.

I still ship bugs. Fewer of them are correctness bugs.
