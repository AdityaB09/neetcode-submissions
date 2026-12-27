class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            bit = (n >> i) & 1        # extract bit i
            res |= bit << (31 - i)    # place at mirrored position
        return res