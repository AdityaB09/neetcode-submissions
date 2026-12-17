class Solution:
    def maxMatrixSum(self, matrix: List[List[int]]) -> int:
        total_sum = 0
        min_abs = 100001
        neg_count = 0

        for row in matrix:
            for val in row:
                abs_val = abs(val)
                total_sum += abs_val
                min_abs = min(min_abs, abs_val)
                if val < 0:
                    neg_count += 1

        if neg_count % 2 == 1:
            return total_sum - 2 * min_abs
        return total_sum