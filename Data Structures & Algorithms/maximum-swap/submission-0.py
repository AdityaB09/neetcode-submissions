class Solution:
    def maximumSwap(self, num: int) -> int:
        digits = list(str(num))
        n = len(digits)
        res = num

        for i in range(n):
            for j in range(i + 1, n):
                digits[i], digits[j] = digits[j], digits[i]
                res = max(res, int("".join(digits)))
                digits[i], digits[j] = digits[j], digits[i]
        return res