class Solution:
    def hammingWeight(self, n: int) -> int:
        n = str(bin(n))
        res = 0
        for c in n:
            if c == "1":
                res += 1

        return res