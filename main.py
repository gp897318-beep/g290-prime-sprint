"""Prime Sprint - final entry: Lucy_Hedgehog prime counting, two-array form.

small[i] = S(i) for i <= sqrt(N); large[j] = S(N//(j+1)).
For each prime p <= sqrt(N) (sp = S(p-1)):
  - large part, first range (j < sqrt(N)//p): the term is
    large[(j+1)*p - 1], applied with a zip over the strided slice
    (loop machinery in C);
  - large part, second range: the term is small[(N//p)//(j+1)];
  - small part (v >= p*p): run-based for p >= 16 (values v in
    [q*p, (q+1)*p) share small[v//p] = small[q], applied per run with
    a slice comprehension), plain loop otherwise.
Everything is computed at run time from N; no lookup tables.
Reads N from /input/<id>.in, writes pi(N) to /output/<id>.out.
"""
import os
from math import isqrt


def _primes_upto(limit):
    if limit < 2:
        return []
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[0:2] = b'\x00\x00'
    sq = isqrt(limit)
    for i in range(2, sq + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:limit + 1:step] = b'\x00' * ((limit - start) // step + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


def pi(n):
    if n < 2:
        return 0
    r = isqrt(n)
    small = [i - 1 for i in range(r + 1)]
    large = [n // i - 1 for i in range(1, r + 1)]
    primes = _primes_upto(r)
    sm = small
    lg = large
    for p in primes:
        sp = sm[p - 1]
        p2 = p * p
        lim = n // p2
        if lim > r:
            lim = r
        k = r // p
        if k > lim:
            k = lim
        if k:
            lg[:k] = [a - b + sp for a, b in zip(lg[:k], lg[p - 1:k * p:p])]
        m = n // p
        for j in range(k, lim):
            lg[j] -= sm[m // (j + 1)] - sp
        if p >= 16 and p2 <= r:
            qs = sm[p:r // p + 1]
            for qi, q in enumerate(range(p, r // p + 1)):
                a = q * p
                b = (q + 1) * p
                if b > r + 1:
                    b = r + 1
                c = qs[qi] - sp
                sm[a:b] = [x - c for x in sm[a:b]]
        else:
            for v in range(r, p2 - 1, -1):
                sm[v] -= sm[v // p] - sp
    return lg[0]


def main():
    # The grader mounts the case at /input and expects the answer at
    # /output; the process driver (grade-local) passes the same mounts
    # as MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR instead, so read the
    # variables with the container paths as fallback.
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    names = os.listdir(input_dir)
    name = names[0]
    with open(os.path.join(input_dir, name), 'r') as f:
        n = int(f.read().strip())
    ans = pi(n)
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    with open(os.path.join(output_dir, out_name), 'w') as f:
        f.write(str(ans) + '\n')


if __name__ == '__main__':
    main()
