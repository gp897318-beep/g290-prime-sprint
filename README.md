# g290-prime-sprint

Entry for make.fun **Prime Sprint: Fastest Prime Counter**
(`u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada`).

`main.py` (Python 3.13, stdlib only) reads N from `/input/<id>.in` and
writes pi(N), the number of primes ≤ N, to `/output/<id>.out`.

## Method

Lucy_Hedgehog prime counting in two-array form, tuned for CPython:

- `small[i] = S(i)` for `i <= sqrt(N)`, `large[j] = S(N//(j+1))`.
- Per prime `p`: the large part is split — the first range uses a zip over
  a strided slice (C loop machinery), the second range uses
  `small[(N//p)//(j+1)]`.
- The small part is run-based for `p >= 16` (values in `[q*p, (q+1)*p)`
  share `small[v//p] = small[q]`, applied per run with a slice
  comprehension), plain loop otherwise.

Everything is computed at run time from N. No lookup tables.

## Local results (this VM, Python 3.12, full process incl. startup)

| Case | N | Time (median, 9 interleaved runs) | Answer |
| --- | --- | --- | --- |
| p1-1e9 | 1,000,000,000 | 0.391 s | 50847534 |
| p2-large | 940,411,208 | ~0.37 s | 47967341 |
| ex2-brief | 1,000,000 | 0.034 s | 78498 |
| ex1-brief | 10 | 0.028 s | 4 |

For comparison on the same machine: plain dict Lucy_Hedgehog 0.59 s,
plain odd-only sieve ~0.47 s at N=1e8 (≈5–6 s projected at N=1e9, over
the 2.5 s cap), Lehmer 1.3–1.5 s.

## License

MIT — see `LICENSE`.
