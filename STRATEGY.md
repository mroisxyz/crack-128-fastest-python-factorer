# Strategy

The metric is CPU time net of a do-nothing control, so the work is to spend as few
Python bytecodes as possible factoring each number. The plan:

1. **Strip small primes first.** Trial division by 2..37 removes most factors of
   smooth inputs and repeated small powers for a handful of `%` operations, and
   shrinks what the expensive search has to see.
2. **Gate with deterministic Miller-Rabin.** The seven-base witness set
   {2, 325, 9375, 28178, 450775, 9780504, 1795265022} is exact for every n < 2^64,
   so no composite ever reaches the rho search and no prime is searched for.
   Perfect squares are split by `isqrt` instead.
3. **Pollard-Brent rho for the rest.** Brent's cycle search with batched gcd over
   128-step blocks, the difference product reduced every 4 multiplications, and a
   backtrack from the block start when the batch gcd comes out equal to n.
4. **Iterate on a stack, cache repeats.** A work stack avoids recursion limits and
   repeated values are factored once.

Measured on the kit's public examples this lands well inside the 0.75 s per-test cap
(p2-full, 128 numbers: about 0.086 s wall including the interpreter start, of which
roughly 0.05 s is Python startup that the null-entry control removes).

Risk: rho is randomised in the polynomial constant; a hard semiprime can take a
different number of steps per run. The entry retries with another constant when a
round fails, and the answers are deterministic in value, so the twice-run
byte-identity check holds.
