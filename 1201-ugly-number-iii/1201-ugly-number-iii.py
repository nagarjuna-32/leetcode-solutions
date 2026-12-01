class Solution:
    def nxt(self, x, m):
        return (x // m + 1) * m

    def jump(self, n, a, b, c):
        ab, bc, ac, abc = lcm(a, b), lcm(b, c), lcm(a, c), lcm(lcm(a, b), c)

        def freq(x):
            return x // a + x // b + x // c - x // ab - x // bc - x // ac + x // abc

        k = (max(n - 3, 0) * abc) // freq(abc)
        return [k, freq(k)]

    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        x, i = self.jump(n, a, b, c)

        for _ in range(i, n):
            x = min(self.nxt(x, a), self.nxt(x, b), self.nxt(x, c))

        return x