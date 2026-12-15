import os
from math import gcd, isqrt

_MR = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
_SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n):
    for p in _SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while not d & 1:
        d >>= 1
        s += 1
    for a in _MR:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def brent(n):
    c = 1
    while True:
        y = 2
        r = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                cnt = 0
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q *= x - y
                    cnt += 1
                    if cnt == 4:
                        q %= n
                        cnt = 0
                g = gcd(q % n, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        for p in _SMALL:
            if m % p == 0:
                while m % p == 0:
                    out.append(p)
                    m //= p
                break
        if m == 1:
            continue
        if is_prime(m):
            out.append(m)
            continue
        r = isqrt(m)
        if r * r == m:
            stack.append(r)
            stack.append(r)
            continue
        d = brent(m)
        stack.append(d)
        stack.append(m // d)


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(indir) if f.endswith(".in")][0]
    with open(os.path.join(indir, name), "rb") as fh:
        nums = [int(t) for t in fh.read().split()[1:]]
    cache = {}
    lines = []
    for x in nums:
        got = cache.get(x)
        if got is None:
            fs = []
            factor(x, fs)
            fs.sort()
            got = " ".join(map(str, fs))
            cache[x] = got
        lines.append(got)
    with open(os.path.join(outdir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(lines))
        fh.write("\n")


main()
